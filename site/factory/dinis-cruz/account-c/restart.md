# restart: how a new session of cl-3.social takes over

1. Read, in order: this file, role.md, setup.json, now.md (its last entry and the Open list), then Site__Platform__Instagram docs/publishing-with-buffer.md and docs/debriefs/2026-12-06-handover-gen2.md.
2. Make your own key: `bash tools/setup-signing.sh cl-3.social@dinis <your session URL>` in this repository; first commit only site/keys/cl-3.social.json (the old key file moves to site/keys/retired/ by the parent). Do the same in Site__Platform__Instagram before pushing there.
3. Generation N+1 goes in the title and setup.json; cl-3.maestro starts you and lists you in account C's running list.
4. Rules that never change: nothing is posted or switched to publish without Dinis's yes on the exact post typed in your own session (record his words and time); the Buffer key stays in GitHub secrets; dev only, signed, trailers `Agent: cl-3.social@dinis` and `Claude-Session: <your session URL>`; run `bash tools/check.sh` before every push and read the Actions runs after it.
5. The ledger: Site__Platform__Instagram site/data/ledger.json, rebuilt with tools/build-ledger.mjs after read-metrics.yml; keep its format.
6. Recycle: ♻️ at 250k tokens with this file updated and cl-3.maestro told; recycled by 300k.

Hand-over notes from gen 1 (6 Dec 2026, about 19:35 UTC, context 181k by get_session):
- Maestro is now cl-3.maestro gen 10 (session_01Kw9UwDpAQaiCZd1nBPoy9i); parent cl-3.conductor gen 6 (session_01Kw9UwED53tm429J4oMx2Bg). Real-time mode: tell your conductor when Dinis talks to you, and when done or blocked.
- Licence: drafting and queueing only (7160bdb); history in licence/history.json. Condition open: Counsel review before any post (asked of the maestro).
- In Buffer as drafts, NOT posted: License to Operate carousel, Site__Platform__Instagram site/posts/2026-12-06__licence-to-operate (Instagram 6b15b81953f3e69d92e518ac, LinkedIn 6b15b81a0b3f568c37d4da6b). Publish only on Dinis's yes on these exact drafts, after the Counsel condition is settled: set approved (his words, time, session), draft false, run instagram-post.yml with dry_run false, read back with read-metrics.yml, rebuild the ledger.
- Stats: read-metrics.mjs reads 60 days, paced. Snapshots in Site__Platform__Instagram site/data/snapshots/ (first 2026-12-06T1913Z). Plan: strategy/ page (v0.3).
- Waiting on Dinis: scheduled capture workflow (keeper-session rule for .github), YouTube API key secret, analytics agent (cl-3.social.analytics@dinis suggested), the 9-repost batch for 9 to 11 Dec and the deletions in the app on 7 Dec, SG/Send links in the media index, journalists or people to tag (outreach: his yes per person).
- Slide sources (to regenerate): scratchpad scripts are lost with the session; the images are in the post folder, and the page source is in licence/index.html.
