"""Register this repository's MCP and skill in a local Codex checkout."""

import argparse
import json
import os
from pathlib import Path
import sys
import tomllib


ROOT = Path(__file__).resolve().parents[1]
SERVER_ARGS = [str(ROOT / "tools" / "archimate_mcp.py")]


def setup():
    config = ROOT / ".codex" / "config.toml"
    expected = {"command": "python3", "args": SERVER_ARGS}
    current = tomllib.loads(config.read_text(encoding="utf-8")) if config.exists() else {}
    configured = current.get("mcp_servers", {}).get("archimate")
    if configured is not None and any(configured.get(key) != value for key, value in expected.items()):
        raise ValueError(f"An existing archimate MCP points elsewhere in {config}")

    skill = ROOT / ".agents" / "skills" / "archimate-redraw"
    source = ROOT / "codex" / "skills" / "archimate-redraw"
    if skill.is_symlink() or skill.exists():
        if skill.resolve() != source:
            raise ValueError(f"An existing skill points elsewhere at {skill}")
    else:
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.symlink_to(Path("../../codex/skills/archimate-redraw"), target_is_directory=True)

    if configured is None:
        config.parent.mkdir(parents=True, exist_ok=True)
        with config.open("a", encoding="utf-8") as handle:
            handle.write(f'\n[mcp_servers.archimate]\ncommand = "python3"\nargs = {json.dumps(SERVER_ARGS, ensure_ascii=False)}\n')
    print("Registered MCP archimate and skill archimate-redraw for this project.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--launch", action="store_true", help="launch Codex with the MCP for this session")
    try:
        if parser.parse_args().launch:
            override = f'mcp_servers.archimate={{command="python3",args={json.dumps(SERVER_ARGS, ensure_ascii=False)}}}'
            os.execvp("codex", ["codex", "-C", str(ROOT), "-c", override])
        setup()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
