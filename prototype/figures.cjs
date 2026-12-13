// Ghép các ảnh chụp từ ca kiểm thử, giữ nguyên nội dung giao diện.
const fs = require('node:fs');
const path = require('node:path');
module.exports = async (browser, images, code, title, rows) => {
  let y = 90;
  let body = '<text x="32" y="53" font-size="32" font-weight="bold">' + title + '</text>';
  for (const [label,key] of rows) {
    const png = images[key];
    const w = png.readUInt32BE(16), h = png.readUInt32BE(20);
    const width = Math.min(1080, w * 1.45), height = Math.ceil(width * h / w);
    body += `<text x="32" y="${y}" font-size="22">${label}</text>
<image x="32" y="${y+14}" width="${width}" height="${height}" href="data:image/png;base64,${png.toString('base64')}"/>`;
    y += height + 62;
  }
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1144" height="${y}" font-family="Arial, sans-serif" fill="#17365d"><rect width="100%" height="100%" fill="white"/>${body}</svg>`;
  const file = path.resolve(__dirname, '../models/archimate',code);
  fs.writeFileSync(file+'.svg',svg);
  const page = await browser.newPage({viewport:{width:1144,height:y}});
  await page.setContent('<style>body{margin:0}</style>'+svg);
  await page.screenshot({path:file+'.png'});
  await page.close();
};
