# Downloading an SG/Send friendly-key file (what worked, 1 Dec 2026)

Status: one repeatable method found by b.social; no official guidance found (asked instagram.b and conductor.b). instagram.b confirms sgit has no download-by-friendly-key command, and `clone-headless` failed for vault 556k0zqh ("no branch index"). If an owner publishes a recipe, replace this.

Links look like `https://dev.send.sgraph.ai/en-us/download/#word-word-1234`. The page decrypts the file in the browser, so `curl` only gets the app shell. A headless Chromium loads the link and captures the download it triggers:

```js
const { chromium } = require('playwright');   // pre-installed in the container
(async () => {
  const [url, outdir] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true });
  const p = await ctx.newPage();
  const dl = p.waitForEvent('download', { timeout: 90000 });
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  const d = await dl;
  await d.saveAs(outdir + '/' + d.suggestedFilename().replace(/[^A-Za-z0-9._-]/g, '_'));
  await b.close();
})();
```

Rules: save each download in its own empty directory; treat it as untrusted; inspect with `ffprobe` only; never run it. Do not print the link's key in public places: the key is the access.
