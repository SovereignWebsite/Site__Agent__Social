# restart: how a new session of cl-3.social takes over

1. Read, in order: this file, role.md, setup.json, now.md (its last entry and the Open list), then Site__Platform__Instagram docs/publishing-with-buffer.md and docs/debriefs/2026-12-06-handover-gen2.md.
2. Make your own key: `bash tools/setup-signing.sh cl-3.social@dinis <your session URL>` in this repository; first commit only site/keys/cl-3.social.json (the old key file moves to site/keys/retired/ by the parent). Do the same in Site__Platform__Instagram before pushing there.
3. Generation N+1 goes in the title and setup.json; cl-3.maestro starts you and lists you in account C's running list.
4. Rules that never change: nothing is posted or switched to publish without Dinis's yes on the exact post typed in your own session (record his words and time); the Buffer key stays in GitHub secrets; dev only, signed, trailers `Agent: cl-3.social@dinis` and `Claude-Session: <your session URL>`; run `bash tools/check.sh` before every push and read the Actions runs after it.
5. The ledger: Site__Platform__Instagram site/data/ledger.json, rebuilt with tools/build-ledger.mjs after read-metrics.yml; keep its format.
6. Recycle: ♻️ at 250k tokens with this file updated and cl-3.maestro told; recycled by 300k.

Hand-over notes from gen 1 (2026-12-07T00:31Z, ♻️: context 381k by get_session, past the 300k recycle point; cost 16.72 USD):
- Maestro: cl-3.maestro gen 10 (session_01Kw9UwDpAQaiCZd1nBPoy9i). Parent: cl-3.conductor gen 6 (session_01Kw9UwED53tm429J4oMx2Bg), which starts gen 2. Real-time mode: tell the conductor when Dinis talks to you, and when done or blocked.
- Licence: 7160bdb; mandate grew 7 Dec 00:15 UTC when Dinis cleared the first posts (licence/history.json). Each post still needs his yes on the exact post, recorded verbatim in post.json approved.
- LIVE: License to Operate carousel v0.1, Instagram https://www.instagram.com/p/DgoIQC8FQ6U/ , LinkedIn PDF https://www.linkedin.com/feed/update/urn:li:ugcPost:7535498589762961408
- SCHEDULED in Buffer: 9 Instagram reposts (Site__Platform__Instagram site/posts/2026-12-06__repost-01..09), 7 to 9 Dec at 08:30, 13:30, 19:30 UTC. After they go out: run read-metrics.yml, add the links (published.channels.instagram.url), rebuild the ledger, save a snapshot. Rotation rule (Dinis 6 Dec): oldest first, no deletion, never within 7 days of a film's last send; next in line after web-summit-galaxy: why-websites (24 Nov), update-1845 (24 Nov), then 27 Nov onwards.
- Tools added: read-metrics reads 60 days, paced; ig-post media_from (reposts reuse the original's files) and linkedin_document (PDF to LinkedIn).
- Stats: snapshots in site/data/snapshots/ (6 Dec 19:13Z, 7 Dec 00:28Z). Plan and findings: strategy/ page. A scheduled capture (3 a day) waits on Dinis: the .github change wants the keeper's session (instagram.c gen 2) or his word; a GitHub Action cannot commit signed, so snapshots go to a release and the next agent commits them.
- Waiting on Dinis: LinkedIn tag (he @-mentions himself in a Buffer draft; read its annotations' serviceEntityId and fill tools/linkedin-mentions.json urn); YouTube API key secret; analytics agent (cl-3.social.analytics@dinis suggested); YouTube slideshow of the licence; Suno song about the licence (account B's lane, routed to the maestro); Portuguese audience and tagging people (outreach: his yes per person).
- To delete in Buffer (superseded drafts): 6b15b81953f3e69d92e518ac, 6b15b81a0b3f568c37d4da6b, 6b15f548e73672f5f7d0f671, 6b15f548ae5ec0475a7a4f62.
- Slide sources are gone with this session; the images and PDF are in the licence post folder, the page source is licence/index.html. To make v0.2: copy the page's content into 1080x1350 HTML slides, render with Playwright, PIL for the PDF.
- Keys held: only this session's signing key (private half in ~/.sw-secret, never printed or committed; public half site/keys/cl-3.social.json here and in Site__Platform__Instagram). No vault keys, no other credentials; nothing to seal. Gen 2 makes its own key.
- Owed to Dinis: the 📬 answer is the summary of the first posts and the open list above.
