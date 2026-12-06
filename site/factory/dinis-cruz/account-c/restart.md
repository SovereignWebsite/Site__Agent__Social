# restart: how a new session of cl-3.social takes over

1. Read, in order: this file, role.md, setup.json, now.md (its last entry and the Open list), then Site__Platform__Instagram docs/publishing-with-buffer.md and docs/debriefs/2026-12-06-handover-gen2.md.
2. Make your own key: `bash tools/setup-signing.sh cl-3.social@dinis <your session URL>` in this repository; first commit only site/keys/cl-3.social.json (the old key file moves to site/keys/retired/ by the parent). Do the same in Site__Platform__Instagram before pushing there.
3. Generation N+1 goes in the title and setup.json; cl-3.maestro starts you and lists you in account C's running list.
4. Rules that never change: nothing is posted or switched to publish without Dinis's yes on the exact post typed in your own session (record his words and time); the Buffer key stays in GitHub secrets; dev only, signed, trailers `Agent: cl-3.social@dinis` and `Claude-Session: <your session URL>`; run `bash tools/check.sh` before every push and read the Actions runs after it.
5. The ledger: Site__Platform__Instagram site/data/ledger.json, rebuilt with tools/build-ledger.mjs after read-metrics.yml; keep its format.
6. Recycle: ♻️ at 250k tokens with this file updated and cl-3.maestro told; recycled by 300k.

Hand-over notes from gen 1: none yet (set-up only, 6 Dec 2026).
