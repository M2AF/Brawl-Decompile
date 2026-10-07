// Test generated button code without requiring a browser/DOM dependency.
const assert = require('node:assert/strict');
const vm = require('node:vm');

async function main() {
  const origin = 'http://127.0.0.1:8767';
  const page = await (await fetch(origin)).text();
  const source = [...page.matchAll(/<script>([\s\S]*?)<\/script>/g)]
    .map(match => match[1]).find(script => script.includes('const refreshButton'));
  assert.ok(source, 'Generated page must include the refresh handler');
  const token = page.match(/name="brawl-refresh-token" content="([^"]+)"/)[1];
  function harness(tokenValue, request) {
    let click;
    let reloads = 0;
    const button = {disabled:false, addEventListener:(_, handler) => {click = handler;}};
    const message = {textContent:''};
    const context = {
      document: {
        getElementById:id => id === 'refresh-status' ? button : message,
        querySelector:() => tokenValue ? {content:tokenValue} : null
      },
      window: {location:{reload:() => {reloads++;}}},
      fetch:request
    };
    vm.runInNewContext(source, context);
    return {button, message, click:() => click(), reloads:() => reloads};
  }
  const offline = harness(null, () => {throw Error('Must not fetch from a file page');});
  await offline.click();
  assert.match(offline.message.textContent, /Brawl Status\.bat/);
  assert.equal(offline.reloads(), 0);

  const failed = harness(token, async () => ({ok:false, json:async () => ({error:'Generator failed'})}));
  await failed.click();
  assert.equal(failed.message.textContent, 'Generator failed');
  assert.equal(failed.button.disabled, false);
  assert.equal(failed.reloads(), 0);

  const disconnected = harness(token, async () => {throw Error('Viewer stopped');});
  await disconnected.click();
  assert.equal(disconnected.message.textContent, 'Viewer stopped');
  assert.equal(disconnected.button.disabled, false);

  const live = harness(token, (path, options) => fetch(origin + path, {
    ...options, headers:{...options.headers, Origin:origin}
  }));
  await live.click();
  assert.equal(live.reloads(), 1, live.message.textContent);
  assert.equal(live.button.disabled, true);
  assert.match(await (await fetch(origin)).text(), /Generated /);
  console.log('PASS: file-page guidance, generator errors, disconnect recovery, live refresh + reload (4 cases)');
}
main().catch(error => {console.error(error); process.exitCode = 1;});
