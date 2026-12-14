#!/usr/bin/env python3
"""Build ArchiMate Open Exchange diagrams from repository JSON files."""

import argparse
import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
NS = "http://www.opengroup.org/xsd/archimate/3.0/"
XSI = "http://www.w3.org/2001/XMLSchema-instance"
ET.register_namespace("", NS)
ET.register_namespace("xsi", XSI)

ELEMENT_TYPES = set("""
    Stakeholder Driver Assessment Goal Outcome Principle Requirement Constraint Meaning Value
    Resource Capability CourseOfAction ValueStream Grouping Location AndJunction OrJunction
    BusinessActor BusinessRole BusinessCollaboration BusinessInterface BusinessProcess
    BusinessFunction BusinessInteraction BusinessEvent BusinessService BusinessObject
    Contract Representation Product
    ApplicationComponent ApplicationCollaboration ApplicationInterface ApplicationFunction
    ApplicationInteraction ApplicationProcess ApplicationEvent ApplicationService DataObject
    Node Device SystemSoftware TechnologyCollaboration TechnologyInterface Path
    CommunicationNetwork TechnologyFunction TechnologyProcess TechnologyInteraction
    TechnologyEvent TechnologyService Artifact Equipment Facility DistributionNetwork Material
    WorkPackage Deliverable ImplementationEvent Plateau Gap
""".split())
RELATIONSHIP_TYPES = set("""
    Composition Aggregation Assignment Realization Serving Access Influence
    Triggering Flow Specialization Association
""".split())


def tag(name):
    return f"{{{NS}}}{name}"


def add(parent, name, kind=None, **attributes):
    if kind is not None:
        attributes[f"{{{XSI}}}type"] = kind
    return ET.SubElement(parent, tag(name), attributes)


def identifier(record, used):
    value = record["id"]
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]*", value):
        raise ValueError(f"Invalid XML identifier: {value!r}")
    if value in used:
        raise ValueError(f"Duplicate identifier: {value}")
    used.add(value)
    return value


def labels(element, record, required=True):
    for field in ("name", "documentation"):
        if field in record or (required and field == "name"):
            value = record[field]
            if not isinstance(value, str) or not value.strip() or re.search(
                r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", value
            ):
                raise ValueError(f"{record['id']}: {field} must be non-empty XML text")
            add(element, field).text = value


def coordinates(record, **minimums):
    attributes = {}
    for field, minimum in minimums.items():
        value = record[field]
        if type(value) is not int or value < minimum:
            raise ValueError(f"{field} must be an integer >= {minimum} in {record!r}")
        attributes[field] = str(value)
    return attributes


def items(record, field):
    records = record.get(field, [])
    if not isinstance(records, list):
        raise ValueError(f"{field} must be an array")
    return records


def build_view(diagrams, view, elements, relationships, used):
    view_id = identifier(view, used)
    diagram = add(diagrams, "view", "Diagram", identifier=view_id)
    labels(diagram, view)
    nodes = {}
    for record in items(view, "nodes"):
        node_id = identifier(record, used)
        element = record["element"]
        if element not in elements:
            raise ValueError(f"{node_id}: unknown element {element!r}")
        parent_id = record.get("parent")
        if parent_id is not None and parent_id not in nodes:
            raise ValueError(f"{node_id}: parent {parent_id!r} must appear first in {view_id}")
        parent = diagram if parent_id is None else nodes[parent_id]
        bounds = coordinates(record, x=0, y=0, w=1, h=1)
        # Open Exchange uses diagram coordinates even inside nested nodes.
        # The parent's position already includes the offsets of its ancestors.
        if parent_id is not None:
            for axis in ("x", "y"):
                bounds[axis] = str(int(parent.get(axis)) + record[axis])
        nodes[node_id] = add(parent, "node", "Element", identifier=node_id,
                             elementRef=element, **bounds)

    for record in items(view, "connections"):
        edge_id = identifier(record, used)
        source, target, relation = record["source"], record["target"], record["relationship"]
        if source not in nodes or target not in nodes:
            raise ValueError(f"{edge_id}: both endpoints must be nodes in {view_id}")
        ends = (nodes[source].get("elementRef"), nodes[target].get("elementRef"))
        if relationships.get(relation) != ends:
            raise ValueError(f"{edge_id}: node endpoints do not match relationship {relation!r}")
        edge = add(diagram, "connection", "Relationship", identifier=edge_id,
                   source=source, target=target, relationshipRef=relation)
        for bendpoint in items(record, "bendpoints"):
            add(edge, "bendpoint", **coordinates(bendpoint, x=0, y=0))


def build_model(spec):
    used = set()
    model = ET.Element(tag("model"), identifier=identifier(spec, used))
    labels(model, spec)
    elements = set()
    element_records = items(spec, "elements")
    if not element_records:
        raise ValueError("The model must contain at least one element")
    element_list = add(model, "elements")
    for record in element_records:
        element_id, kind = identifier(record, used), record["type"]
        if kind not in ELEMENT_TYPES:
            raise ValueError(f"{element_id}: unknown element type {kind!r}")
        labels(add(element_list, "element", kind, identifier=element_id), record)
        elements.add(element_id)

    relationships = {}
    relation_records = items(spec, "relationships")
    relationship_list = add(model, "relationships") if relation_records else None
    for record in relation_records:
        relation_id, kind = identifier(record, used), record["type"]
        source, target = record["source"], record["target"]
        if kind not in RELATIONSHIP_TYPES:
            raise ValueError(f"{relation_id}: unknown relationship type {kind!r}")
        if source not in elements or target not in elements:
            raise ValueError(f"{relation_id}: both endpoints must reference model elements")
        relation = add(relationship_list, "relationship", kind, identifier=relation_id,
                       source=source, target=target)
        if "accessType" in record:
            mode = record["accessType"]
            if kind != "Access" or mode not in ("Access", "Read", "Write", "ReadWrite"):
                raise ValueError(f"{relation_id}: invalid Access mode {mode!r}")
            relation.set("accessType", mode)
        if "isDirected" in record:
            directed = record["isDirected"]
            if kind != "Association" or type(directed) is not bool:
                raise ValueError(f"{relation_id}: isDirected requires a boolean on Association")
            relation.set("isDirected", str(directed).lower())
        labels(relation, record, required=False)
        relationships[relation_id] = (source, target)

    views = items(spec, "views")
    if views:
        diagrams = add(add(model, "views"), "diagrams")
        for view in views:
            build_view(diagrams, view, elements, relationships, used)

    summary = {"elements": len(elements), "relationships": len(relationships), "views": len(views)}
    return model, summary


def run_tool(name, spec_path):
    if not isinstance(spec_path, str) or Path(spec_path).is_absolute():
        raise ValueError("Use a repository-relative JSON path under models/archimate/")
    source = (ROOT / spec_path).resolve()
    if not source.is_relative_to((ROOT / "models" / "archimate").resolve()) or source.suffix != ".json":
        raise ValueError("Use a repository-relative JSON path under models/archimate/")
    model, summary = build_model(json.loads(source.read_text(encoding="utf-8")))
    if name == "build_exchange":
        destination = source.with_suffix(".exchange.xml")
        ET.indent(model)
        with NamedTemporaryFile(dir=source.parent, delete=False) as temporary:
            temp_path = Path(temporary.name)
            try:
                ET.ElementTree(model).write(temporary, encoding="utf-8", xml_declaration=True)
                temporary.write(b"\n")
                temporary.close()
                temp_path.replace(destination)
            finally:
                temp_path.unlink(missing_ok=True)
        summary["output"] = destination.relative_to(ROOT.resolve()).as_posix()
    return summary


TOOLS = {
    "validate_model": "Check ArchiMate JSON types, IDs, references and geometry.",
    "build_exchange": "Build editable ArchiMate Open Exchange XML beside its JSON source.",
}
INPUT_SCHEMA = {
    "type": "object",
    "properties": {"spec_path": {"type": "string", "description": "JSON path under models/archimate/"}},
    "required": ["spec_path"],
    "additionalProperties": False,
}
PROTOCOL_VERSIONS = ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25")
MODEL_ERRORS = (OSError, RuntimeError, ValueError, KeyError, TypeError, AttributeError)


def response(request):
    envelope = {"jsonrpc": "2.0", "id": request.get("id") if isinstance(request, dict) else None}
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0" or not isinstance(
        request.get("method"), str
    ):
        return {**envelope, "error": {"code": -32600, "message": "Invalid request"}}
    if "id" not in request:
        return None
    method, params = request["method"], request.get("params", {})
    if not isinstance(params, dict):
        return {**envelope, "error": {"code": -32602, "message": "Invalid params"}}
    if method == "initialize":
        version = params.get("protocolVersion")
        result = {
            "protocolVersion": version if version in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[-1],
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "archimate", "version": "1.0.0"},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [
            {"name": name, "description": description, "inputSchema": INPUT_SCHEMA}
            for name, description in TOOLS.items()
        ]}
    elif method == "tools/call":
        name, arguments = params.get("name"), params.get("arguments", {})
        if not isinstance(name, str) or name not in TOOLS:
            return {**envelope, "error": {"code": -32602, "message": "Unknown tool"}}
        try:
            result = {"content": [{"type": "text", "text": json.dumps(run_tool(name, **arguments))}]}
        except MODEL_ERRORS as error:
            result = {"isError": True, "content": [{"type": "text", "text": str(error)}]}
    else:
        return {**envelope, "error": {"code": -32601, "message": "Method not found"}}
    return {**envelope, "result": result}


def serve():
    for line in sys.stdin:
        try:
            reply = response(json.loads(line))
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        if reply is not None:
            print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", nargs="?", choices=TOOLS, help="omit to start the stdio MCP server")
    parser.add_argument("spec_path", nargs="?")
    args = parser.parse_args()
    if bool(args.tool) != bool(args.spec_path):
        parser.error("provide both a tool and a JSON path, or neither")
    if args.tool:
        try:
            print(json.dumps(run_tool(args.tool, args.spec_path)))
        except MODEL_ERRORS as error:
            parser.exit(1, f"{error}\n")
    else:
        serve()
