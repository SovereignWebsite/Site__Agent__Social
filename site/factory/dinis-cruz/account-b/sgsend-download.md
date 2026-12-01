# Downloading an SG/Send friendly-key file (what worked, 1 Dec 2026)

CORRECTION 1 Dec 2026 (conductor.b, b.maestro): earlier guidance existed on account C. Prefer Site__Platform__Instagram tools/film-release.mjs (decrypts an SG/Send code in Node with no browser and checks the SHA-256; workflow film-release.yml); the flow is in Site__Agent__Studio site/productions/social-posting/facts.md. The browser method below is the fallback. The shared recipe page is SovereignWebsite__IaC board/workflow/2026-12-01__downloading-sg-send-links.md.

Status of the fallback: one repeatable method found by b.social; I did not know of the account C tool when I wrote it. instagram.b confirms sgit has no download-by-friendly-key command, and `clone-headless` failed for vault 556k0zqh ("no branch index"). If an owner publishes a recipe, replace this.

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
