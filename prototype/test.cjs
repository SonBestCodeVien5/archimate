const { chromium } = require('playwright-core');
const { pathToFileURL } = require('node:url');
const assert = require('node:assert/strict');

(async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1366, height: 768 } });
    const images = {};
    async function capture(name,selector){
      if(process.argv.includes('--figures')){
        images[name]=await page.locator(selector).screenshot({animations:'disabled'});
      }
    }
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(pathToFileURL(__dirname + '/index.html').href);
    const click = text => page.getByRole('button', { name: text, exact: true }).click({ timeout: 3000 });
    const role = value => page.selectOption('#org', value);
    const tab = name => page.click('[data-tab="' + name + '"]');
    const last = () => page.evaluate(() => audit[0]);
    const check = async (id, decision) => {
      const entry = await last();
      assert.equal(entry.decision, decision);
      console.log(id, entry.org, entry.action, entry.res, entry.decision, entry.reason);
    };
    await tab('sharing');
    await capture('grant','#grantTable tr:nth-child(2)');
    await tab('authorize');
    await click('Đánh giá policy');
    await check('T-01', 'ALLOW');
    await tab('overview');
    await click('1 · Đọc nguồn gốc');
    await check('T-02', 'ALLOW');
    await capture('allow','#authResult');
    assert.match(await page.innerText('#authResult'), /Nông sản X · Farm A/);
    await tab('overview');
    await click('2 · Ghi chế biến');
    await check('T-03', 'ALLOW');
    assert.equal(await page.evaluate(() => timeline[1].type), 'PROCESSING_COMPLETED');
    const before = await page.evaluate(() => timeline);
    await tab('authorize');
    await click('Thử Processor sửa Harvest');
    await check('T-04', 'DENY');
    await capture('deny','#authResult');
    assert.deepEqual(await page.evaluate(() => timeline), before);
    await tab('audit');
    assert.match(await page.innerText('#auditTable'), /ACTION_OUT_OF_SCOPE/);
    await capture('audit','#auditTable');
    await role('LOGISTICS-C');
    await tab('events');
    await click('Thêm sự kiện');
    await check('T-05', 'ALLOW');
    assert.equal(await page.evaluate(() => timeline.at(-1).org), 'LOGISTICS-C');
    await role('INSPECTOR-D');
    await tab('events');
    await click('Thêm sự kiện');
    await check('Inspection','ALLOW');
    await role('FARM-A');
    await tab('events');
    await capture('timeline','#eventTable');
    await role('PLATFORM');
    await page.evaluate(() => publish());
    await check('T-09c','DENY');
    assert.equal((await last()).org, 'PLATFORM');
    assert.equal((await last()).action, 'PUBLISH_PROFILE');
    assert.equal((await last()).reason, 'NOT_REVIEWER');
    assert.equal(await page.evaluate(() => Boolean(profile)), false);
    await role('RETAIL-E');
    await tab('overview');
    await click('3 · Retail E duyệt hồ sơ');
    await check('T-09d','ALLOW');
    assert.equal((await last()).org, 'RETAIL-E');
    assert.equal((await last()).action, 'PUBLISH_PROFILE');
    await tab('overview');
    await click('4 · Xem QR');
    await check('T-09a','ALLOW');
    await capture('qr','#profile');
    assert.match(await page.innerText('#profile'), /Chế biến/);
    assert.doesNotMatch(await page.innerText('#profile'), /GR-001|AuditRecord|HARVEST-EVENT/);
    assert.equal(await page.locator('.tabs button:visible').count(), 1);
    await click('Thử đọc audit');
    await check('T-09b','DENY');
    await click('Đặt lại demo');
    await role('RETAIL-E');
    await tab('authorize');
    await click('Đánh giá policy');
    await check('T-06','DENY');
    await role('FARM-A');
    await tab('sharing');
    await page.locator('#grantTable button').first().click();
    await check('T-07a','ALLOW');
    await tab('overview');
    await click('1 · Đọc nguồn gốc');
    await check('T-07b','DENY');
    await role('FARM-A');
    await tab('events');
    await click('Đính chính sự kiện gốc');
    await check('T-12','ALLOW');
    await capture('correction','#eventTable');
    assert.deepEqual(await page.evaluate(() => timeline[0]), before[0]);
    assert.equal(await page.evaluate(() => timeline[1].quantityKg), 95);
    assert.equal(await page.evaluate(() => timeline[1].reference_event_id), before[0].id);
    await tab('sharing');
    await click('Cấp quyền');
    await check('Grant','ALLOW');
    await tab('overview');
    await click('1 · Đọc nguồn gốc');
    await check('Regrant','ALLOW');
    await page.fill('#requestPurpose','Khác');
    await click('Đánh giá policy');
    await check('Purpose','DENY');
    await page.selectOption('#resource','LOT-2026-002');
    await click('Đánh giá policy');
    await check('Resource','DENY');
    await role('PLATFORM');
    await tab('audit');
    await capture('revoked','#auditTable');
    assert.deepEqual(errors, []);
    if(process.argv.includes('--figures')){
      const figure = require('./figures.cjs');
      await figure(browser, images, 'P-01', 'Chia sẻ và công bố hồ sơ', [
        ['Quyền của Processor B', 'grant'], ['Đọc nguồn gốc', 'allow'],
        ['Lịch sử lô do Farm A đối chiếu', 'timeline'], ['Hồ sơ công khai sau khi Retail E duyệt', 'qr']
      ]);
      await figure(browser, images, 'P-02', 'Từ chối và lưu vết', [
        ['Processor B yêu cầu UPDATE_HARVEST', 'deny'], ['Nhật ký của Processor B', 'audit'],
        ['Đính chính của Farm A trong lượt thử mới', 'correction'],
        ['Thu hồi, cấp lại và kiểm tra phạm vi', 'revoked']
      ]);
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
