// Shared browser session for every capture script: system Chrome, a signed-in session cookie,
// the DOM redaction layer, and (optionally) routing the canonical host through a local proxy.
//
// Env:
//   APP_HOST       canonical origin, e.g. https://app.example.org   (required)
//   COOKIE_NAME    session cookie name                                (required)
//   COOKIE_FILE    file holding only the cookie value, mode 0600      (default ./session.cookie)
//   PEOPLE_FILE    JSON array of names to replace with "a site admin" (default ./people.json, optional)
//   PROXY          e.g. http://127.0.0.1:18081 when the ingress is down and you port-forward instead
//   CHROME         path to Chrome (default: macOS system Chrome)
//
// Never print the cookie. Keep session.cookie and people.json out of git.
const { chromium } = require('playwright-core'); const fs = require('fs');
const HOST = process.env.APP_HOST; const COOKIE = process.env.COOKIE_NAME;
if (!HOST || !COOKIE) throw new Error('set APP_HOST and COOKIE_NAME');
const read = (f, d) => (fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : d);

module.exports.open = async (dpr = 2) => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
  const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: dpr, colorScheme: 'dark' });
  const people = JSON.parse(read(process.env.PEOPLE_FILE || 'people.json', '[]'));
  await ctx.addInitScript(`window.__PEOPLE=${JSON.stringify(people)};`);
  await ctx.addInitScript({ path: __dirname + '/redact.js' });
  const cookie = read(process.env.COOKIE_FILE || 'session.cookie', '').trim();
  if (cookie) await ctx.addCookies([{ name: COOKIE, value: cookie, domain: new URL(HOST).hostname, path: '/', httpOnly: true, secure: true, sameSite: 'Lax' }]);
  if (process.env.PROXY) {
    await ctx.route(HOST + '/**', async route => {
      const u = new URL(route.request().url());
      try { const r = await route.fetch({ url: process.env.PROXY + u.pathname + u.search, maxRedirects: 0, timeout: 300000 }); await route.fulfill({ response: r }); }
      catch (e) { await route.abort(); }
    });
  }
  return { b, ctx, HOST };
};
