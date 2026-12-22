# now (updated 2026-11-26T15:37Z)

- Key published (4ddbdc4). Plan v0.1 written: [plan.md](plan.md); sent to maestro.b, who passes the platform-site notes to b.sites and the open questions to Dinis.
- suno.b: episode 1 is nine liked songs with a labelled synthetic presenter. Its plan: Site__Platform__Suno docs/podcast/plan.md. Cut files and covers wait on Dinis's word (credits). I can use links, timings, caption drafts and credit lines now.
- Open: gather public, dated Spotify for Podcasters specs for suno.b; read suno.b's plan; ask instagram.b what its card format is.
- Posts needing a cut file or cover are marked "waiting for material" in the calendar.

## 2026-11-28T02:32Z
- Reviewed Showreel 1 from higgsfield-portfolio.b: see posts/2026-11-28-showreel-v1.md. Not approved; five fixes sent back. I owe sourced channel limits and Buffer media-upload facts.

## 2026-11-28T02:38Z
- First-pass channel limits: channel-limits.md (to confirm on primary pages). Showreel 1 is blocked on the ElevenLabs Music licence; higgsfield-portfolio.b made a voice-only cut, but the voice may also be in scope.

## 2026-12-01T19:55Z
- Padel guided tour (lesson-tour v0.5): film approved by Dinis per approval.json; card and caption drafts in posts/2026-12-01-padel-guided-tour.md; not scheduled; waiting on film shapes, caption/channel yes, and a person for Buffer.

## 2026-12-01T20:00Z
- Adopted instagram.b's card convention (Site__Platform__Instagram site/posts/README.md, post.json). Wrote sgsend-download.md. Padel film shapes checked: the link sent last is portrait 720x1280, the link sent first is landscape 1280x720; both WebM VP9/Opus, so MP4 conversion is needed (b.padel.studio doing it).

- Correction: I had written the two SG/Send link keys into these public files (commit 9b47095). Removed in the next commit; they remain in git history. Never write a link key in a repository: the whole link is a secret.

- MP4s from b.padel.studio received via vault, checksums verified, label seen in 5 frames; draft post.json files written (posts/2026-12-01__padel-guided-tour/). Waiting on Dinis: captions, channels, Buffer route, and a person to put it in Buffer.

- b.padel.studio checked the end card (frames at 151, 153, 155.5 s): readable; my 150 s frame was inside a 0.4 s fade (their check, not mine). Portrait label is small at the top edge: a person checks each platform preview; a label-lower, larger version would be v0.6 and needs Dinis's yes (his approval names v0.5 files).

## 2026-12-01T20:08Z
- CORRECTION from b.maestro: sending is instagram.c's Buffer pipeline (account C), not a person by hand and not instagram.b. role.md, plan.md, agent.json and channel-limits.md corrected. Padel cards are now one folder per post (portrait: instagram, linkedin, youtube, youtube@d8924f; landscape: linkedin, youtube, youtube@d8924f) using Dinis's exact WebM files by sha256; c.maestro routes them. Post nothing until Dinis decides about the exposed link keys.

- conductor.b confirmed the SG/Send route exists on account C (film-release.mjs); my Chromium recipe is now marked as the fallback. Open: who sends for account B (Dinis decides).

## 2026-12-01T20:39Z
- Channel limits confirmed on primary pages (YouTube, LinkedIn, Buffer, Instagram Reels, Spotify): see channel-limits.md. Still unconfirmed on a platform page: Instagram hashtag limit, Instagram and LinkedIn text limits (our tool enforces 2,200 and 3,000). Holding the padel cards and the two links until account C answers.

## 2026-12-01T20:55Z
- Applied instagram.c's guide (reference/publishing-with-buffer-from-instagram-c.md): cards rewritten (media_release, per-channel captions, youtube.type, LinkedIn landscape only). Blocker: an MP4 must reach a release; handed-over files are WebM. Waiting on Dinis (a or b) and account C.

- 2026-12-01T21:01Z: Dinis chose option (b): b.padel.studio's MP4s are the media. Cards updated with sha256 and bytes. Next: SG/Send shares of the MP4s for film-release.yml, code given privately to instagram.c.

- 2026-12-01T21:13Z: Keeper of Site__Platform__Buffer. Attached with push; first commit d1bdb1d adds only site/keys/b.social.json (signed). Plan: reuse instagram.c's workflows and guide and link back; vault-release.yml draft in actions/; nothing under .github/ until Dinis says yes here.

## 2026-12-01T21:14Z
- LESSON: my commit trailers must be ONE contiguous block (Agent, Claude-Session, then any Co-Authored-By, no blank line between). I had a blank line before Co-Authored-By, so the signer check saw no Agent: trailer and refused every push (Signers and Pages failed on 4ddbdc4 and all later commits in Site__Agent__Social, and on d1bdb1d in Site__Platform__Buffer). tools/check.sh does not run the signer check: after every push I must read the GitHub runs (gh api repos/<owner>/<repo>/actions/runs?head_sha=<sha>) and fix a failure before saying it is done.

## 2026-12-01T22:02Z
- Dinis (via conductor.b, 21:56 UTC 1 Dec, verbatim: "account c is currently not operational, so we send it from here"): account B sends. Using the existing route in Site__Platform__Instagram as is. Done: key published there (615ab2a; Signers and Pages succeeded). Next: two fresh SG/Send shares sealed to my key from b.padel.studio, then film-release.yml, then two post folders (draft true, approved scope draft), dry run, drafts in Buffer, Dinis reviews, his yes with his words and time before publishing. Not yet verified: that my token can start workflow runs.

## 2026-12-01T22:21Z
- DRAFTS IN BUFFER (nothing published): six drafts for the padel tour v0.5 from Site__Platform__Instagram posts 2026-12-01__padel-guided-tour-portrait (instagram, youtube agent channel, youtube Dinis) and -landscape (linkedin, youtube agent, youtube Dinis). Steps: film-release.yml runs 46756080038 and 46756224256 (MP4s on release films-2026-12, hashes checked, sizes match); dry runs passed; drafts runs 46757622441 and 46757796922; read back with read-metrics run 46758575023: all draft, no due date, AI label on (Instagram, YouTube), YouTube type short (portrait) and regularVideo (landscape), cover offset 600 ms. Post cards committed at 78bb071 and cdee32b (Signers and Pages succeeded). Waiting on Dinis: review in Buffer, then his yes on the exact version with his words and time; then I switch the same drafts to publish (instagram-post.yml, dry_run false, approved scope publish). Checks for a person: the small top-right label and the bottom-fifth captions in the portrait cut under Reels and Shorts overlays; LinkedIn has no AI-label control in Buffer.

## 2026-12-02T04:05Z
- Padel guided tour v0.5 PUBLISHED on Dinis's yes (typed in my session). Six sends via Site__Platform__Instagram instagram-post.yml, all read back as sent. Portrait: Instagram https://www.instagram.com/reel/DgboVAFBpL2/, YouTube agent https://www.youtube.com/watch?v=6Ng4o-Kc6cg, YouTube Dinis https://www.youtube.com/watch?v=wtt80mMhp-o. Landscape: LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7533740001428357121, YouTube agent https://www.youtube.com/watch?v=Ayi9SfQYmaI, YouTube Dinis https://www.youtube.com/watch?v=fb_fwFd9_2c.
- Ledger rebuilt (38 posts, Site__Platform__Instagram 75a6f5e); copy sent to studio.b. Reported to conductor.b, b.maestro and b.padel.studio.
- Open: 25 unmarked ledger gaps (tools/ledger-gaps.json) need reasons; Showreel 1 waits on the ElevenLabs Music licence; a person should eyeball the AI label and burned-in captions in the portrait cut against platform overlays.

## 2026-12-02T11:10Z
- PrompTugal showreel v1 PUBLISHED at 10:58Z on Dinis's typed yes (he moved it from 3 Dec 09:00 to now). Landscape 16:9, 87.83 s, from b.showreel via an SG/Send transfer; film-release.yml attached it (I extended film-release.mjs to read a transfer link: Site__Platform__Instagram 9a8d1f2). LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7533847023360602112, YouTube agent https://www.youtube.com/watch?v=7il8pK2gzaw, YouTube Dinis https://www.youtube.com/watch?v=55zVDGT0Eaw. Card: site/posts/2026-12-02__promptugal-showreel-v1; ledger 39 posts at 8320376.
- Open for a person: YouTube 'altered or synthetic content' switch on both videos; captions.en.vtt upload if wanted. studio.b has the ledger copy at 75a6f5e (fea1526); the 8320376 copy is offered.
- New source of posts: b.showreel.shorts (session_01Kw9UwCLHayZG9vpZPmMTmn) will send Instagram and Shorts cards; each needs Dinis's yes.

## 2026-12-05T15:40Z
- Padel player reel v0.11 ("cocoa-gold-0808", an old-style SG/Send share from Dinis) SENT NOW, not scheduled, to YouTube (both channels, Short) and LinkedIn on Dinis's typed yes; no spoken voice (speech false), text names no person. Instagram not sent: Dinis posted it himself. Card: Site__Platform__Instagram site/posts/2026-12-05__padel-player-reel-v0-11; Buffer ids on the card (run 47535696853). film-release.mjs fixed for old share codes (9a0eff6). Open: read back the live links and tell Dinis.
- Open: HWM v1.0 posts scheduled 5 Dec 09:00Z; read back and record the live links.

## TODO (Dinis, 5 Dec 2026): a render / record option on the conservatoire films
- Ask: add the video recorder (render) option to the Seven Sisters Conservatoire draft films, so Dinis can produce the portrait and landscape versions for publishing himself. Page he named: https://ssc-folk-heritage.video.cells.sovereignweb.site/drafts/film3-v0.4/ (the same for the other drafts: film4 v0.2, film4 elevator v0.2, film5 v0.1, film6 v0.1). He says "we have done that on other videos".
- Found so far: the cell's player (AgileCell__Video__SSC-Folk-Heritage site/player/player2.js) already has a capture action (MediaRecorder on the canvas, with the voice track, file named by film, version and size). The draft pages' markup has only Play, Previous, Next, seek, Landscape 16:9 and Full screen: no capture button. I found no page in my clones that shows the pattern he means.
- Next: get from Dinis one link to a video that has the recorder; then either ask the cell's agent (ssc.conductor, c.productions) to add the button and the portrait/landscape choice, or do it if Dinis says so. I have changed nothing in the cell repository.
- Reminders: no naming the conservatoire or Mondweep in post text without consent; posting the films needs Dinis's typed yes and the cell's final release files.

## 2026-12-07T05:20Z
- Factory City rock (landscape, from suno.b, file dropped by Dinis) SENT NOW to YouTube (both, regular video) and LinkedIn on his typed yes: card site/posts/2026-12-07__factory-city-rock-landscape in Site__Platform__Instagram (Buffer ids on it, run 47754748197). Portrait cut for Instagram and YouTube Shorts is being rendered for Dinis to see first (title at the top); not sent. Open: read back the live links.

## TODO (Dinis, 7 Dec 2026): a video about the "film release" workflow, as a request to the Factory
- Ask: add to the request to our services factory (the Factory board; the Workshop / Production Office / Factory services) a video that explains the workflow we just used, which Dinis calls "such a cool workflow" and thinks is not documented yet: a person drops an MP4 into a session; the agent hashes and checks it; it goes up as an encrypted SG/Send transfer (SGMETA envelope, AES-256-GCM, key only in a private file); film-release.yml fetches, decrypts and verifies the hash and puts it on a GitHub release; a post card (post.json, with the approval words) goes through a dry run; instagram-post.yml sends it to Buffer for Instagram, LinkedIn and both YouTube channels; read-metrics reads back the live links.
- To do next: find the right Factory request (or open one; I do not yet know its number) and give it this brief; I will not name it F-number from memory. Ask Dinis or b.maestro which request this joins. Source notes: Site__Platform__Instagram docs/tools.md, docs/lessons.md, docs/AGENT.md; my sgsend-download.md; tools/film-release.mjs.

## 2026-12-08T14:20Z
- Padel coach reel v3.6 preview received from Dinis (signed off by the coach, v3.7 final to come). Materials and text prepared, not sent: posts/2026-12-08-padel-coach-reel-v3.7.md. Open: v3.7 file, Dinis's yes on text (naming the coach), speech yes/no, layout fixes. Factory City (landscape and portrait) and the padel player reel are live and their links are on the cards.

## 2026-12-08T16:10Z
- Padel coach reel (file cut-v3.8-take-a.mp4, Dinis's "final version") PUBLISHED now on his typed yes to Instagram, YouTube x2 (Shorts) and LinkedIn: Instagram https://www.instagram.com/reel/DgsYCKxM-qv/, YouTube agent https://www.youtube.com/shorts/K7TqBRNhif0, YouTube Dinis https://www.youtube.com/shorts/bWotIoroDig, LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7536096386077929473. Card site/posts/2026-12-08__padel-coach-reel-v3-8a in Site__Platform__Instagram. Text named the coach on Dinis's yes; no AI voice (speech false); Suno music credited. Layout notes told to Dinis (titles at y 246, right-edge text, bottom label).

## 2026-12-10T19:15Z
- Bookvault film ("My book, printed on demand by API", F-0012 video v0.2 portrait, from the book team) PUBLISHED now on Dinis's typed yes to all four channels: Instagram https://www.instagram.com/reel/Dgx3inNtiDL/, YouTube agent https://www.youtube.com/shorts/3XhPVgJzT3M, YouTube Dinis https://www.youtube.com/shorts/W0yy97car3U, LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7536868912899031040. Card site/posts/2026-12-10__bookvault-print-on-demand-v0-2 in Site__Platform__Instagram. Dinis's own voice (speech false); his Amazon link in the text. The end card shows a contact email; Dinis told.

## 2026-12-11T12:05Z
- Natal de Elvas (portrait, captioned, 148.5 s, from cl-8.suno via an SG/Send vault Dinis linked; cloned with sgit clone using the default server, key from stdin) SENT NOW to Instagram, YouTube x2 (Shorts) and LinkedIn on Dinis's typed word. YouTube agent https://www.youtube.com/shorts/Bazz-aTHiwY, YouTube Dinis https://www.youtube.com/shorts/tUb3ZoVKCj8, LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7537122155071721472; Instagram was still sending at the first read (Buffer id 6b1be39ab3df1db4e3f99cd7), link to follow. Card site/posts/2026-12-11__natal-de-elvas-portrait in Site__Platform__Instagram. Text says voice made by AI (sung by Suno), Suno song link, Claude credited as the film's own end card does.
- Method note for a vault link (https://<host>/en-gb/#<passphrase>:<vault id>): `printf '%s' '<passphrase>:<vault id>' | sgit clone - <dir>` with no --base-url (the dev.vault host is the web page, not the API). Never print the key.

## 2026-12-14T01:50Z
- Agent Observatory video: v1 (static screenshots, Factory City rock) shown to Dinis; he likes it but wants more movement (zoom in, move around, zoom out per screenshot) and a NEW song that explains each area in order (Galaxy, Organisation, Network, Timeline, Mission Control, Public data only). Brief sent to suno.b (session_01Kw9UwAwZ5JHkJXJQh9Ym17) at 14 Dec: ~70 to 80 s, section per area, facts only from the screenshots; asked for the Suno link, section and word timings, and the audio by SG/Send link or Dinis dropping it. The camera-move renderer is ready: actions/observatory-video-render.py (config re-times it to the song). When the song arrives: retime scenes to the sections, render, show Dinis; post only on his typed yes with the text (not yet decided: "448 Claude agents across 8 accounts" is his sentence, the screenshots say 448 agent labels and 7 accounts). Nothing posted.

## 2026-12-14T02:25Z
- suno.b's song "The Agent Observatory" is ready (https://suno.com/song/b560f331-2568-44bc-8864-d7c987950746, 72.64 s, indie rock, female vocal, timings in Site__Platform__Suno site/lyrics/the-agent-observatory.timings.json). The video is pre-timed to its sections (config in actions/observatory-video-render.py header) and tested on stills. WAITING for the audio file: Suno downloads on that account need Dinis's word; suno.b has no SG/Send, so Dinis drops the file in my session. Then: render, show Dinis, post only on his typed yes.

## 2026-12-14T02:25Z
- Agent Observatory v2 (portrait, 72.64 s, suno.b's song The Agent Observatory) SCHEDULED in Buffer for 14 Dec 09:30Z (Instagram, YouTube x2 Shorts, LinkedIn) on Dinis's typed word; card site/posts/2026-12-14__agent-observatory-portrait in Site__Platform__Instagram, ids on it. A reminder is set for 09:50Z to read back the links. Text uses "448 agent labels" and gives no account count (his sentence said 8 accounts, the screenshots 7).
- Repost experiment data captured before Dinis deletes the nine reposts (7 to 9 Dec): site/data/repost-experiment/ and snapshots/2026-12-14T0219Z.json in Site__Platform__Instagram (1c40b5e). Reposts 55 views, 0 reactions; originals 75 views, 10 reactions. The regular snapshots stopped after 7 Dec 00:28; read-metrics runs by hand only. Open: Dinis to say what "delete from the pipeline" means (the Instagram posts, the Buffer posts, the post folders, or all).

## 2026-12-14T09:55Z
- Agent Observatory v2 PUBLISHED at 09:30Z as scheduled, all four channels sent with no errors: Instagram https://www.instagram.com/reel/Dg7IraVBeN0/, YouTube agent https://www.youtube.com/shorts/NofmoIniGYE, YouTube Dinis https://www.youtube.com/shorts/_Y8cxstpHOU, LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7538173573316673537. Links recorded on the card. Open for Dinis: the YouTube "altered or synthetic content" switch on both videos.

## 2026-12-14T21:30Z
- MyKneeScore walkthrough (F-0041 rec-02 v1.0) fetched from vault 1xbx1xfl and checked (both cuts, hashes match the conductor's, 150 s, real voice). NOT released or sent: waiting for Dinis's own typed yes in my session, and the ElevenLabs Creator terms are unconfirmed. Plan and text: posts/2026-12-14-mykneescore-rec02-v1.0.md.

## 2026-12-14T22:50Z
- Second F-0041 video relayed for publishing: rec-03 v0.3 "Answering a simple AWS question" (91.0 s, landscape and portrait, vault 1xbx1xfl recordings/rec-03/; handover note in Site__Agent__Studio site/factory/dinis-cruz/cl-2/video-editor/1/handover-social.md). Relayed words only (Dinis in video-editor-1's session ~22:40 UTC: "These are great, can you hand them over to the social agent for publishing?"): NOT his word to me, so nothing fetched for release or sent. Frames carry a "rec-03 v0.3 · 2026-12-14 · draft" stamp (a re-render without it is a small job for the editor via the conductor). AWS account name redaction checked by two agents. Waiting with the MyKneeScore video (rec-02) for Dinis's typed yes, channels and times.

## 2026-12-14T23:15Z
- MyKneeScore walkthrough (F-0041 rec-02 v1.0) PUBLISHED now on Dinis's typed yes (he also confirmed the ElevenLabs terms allow it; "put the landscape on LinkedIn"): YouTube agent https://www.youtube.com/watch?v=nZqtVGo6gBo, YouTube Dinis https://www.youtube.com/watch?v=StZ3rp7P_FM, LinkedIn https://www.linkedin.com/feed/update/urn:li:ugcPost:7538376649407627264, Instagram https://www.instagram.com/reel/Dg8lALMzvai/. Files remuxed without the title tag (media identical). Cards 2026-12-14__mykneescore-walkthrough-landscape and -portrait.
- AWS question (rec-03 v0.3) SCHEDULED for 15 Dec 09:30Z (YouTube x2, LinkedIn landscape; Instagram portrait), with the small "draft" stamp as delivered (swap if a clean render arrives before then). Reminder set for 09:50Z to read back and send links to Dinis, cl-2.services.conductor gen 4 and b.maestro gen 14. Cards 2026-12-15__aws-question-landscape and -portrait.

## 2026-12-14T23:30Z
- RULE (Dinis, typed 14 Dec): on YouTube always publish BOTH cuts: the landscape as a regular video and the portrait as a Short, on both YouTube channels. I had sent only the landscape on YouTube for MyKneeScore and the scheduled AWS video; fixed. MyKneeScore Shorts live: agent https://www.youtube.com/shorts/hM0TvTuTt34, Dinis https://www.youtube.com/shorts/Yfg6XW3G09k. AWS question Shorts (both channels) scheduled for 15 Dec 09:30Z with the other four; the 09:50Z reminder reads back all six posts (YouTube x2 regular, YouTube x2 Shorts, LinkedIn, Instagram).

## 2026-12-15T00:50Z
- Third F-0041 video relayed: rec-04 (the making-of / how-to video). Relayed words (Dinis in cl-2.services.video's session ~00:45 UTC): "The how to video is perfect, can you hand it over to social and ask to be published at 12pm". Slot 12:00 on 15 Dec (UK time = UTC in December). v1.0 (the v0.3 without the draft stamp) is being rendered by editor-2 and checked by the video agent, then goes to vault 1xbx1xfl recordings/rec-04-making-of/work/v1.0/. It has an ElevenLabs voiceover and music (Dinis confirmed ElevenLabs terms for rec-02; ask whether that covers this too). NOT his word to me: put to Dinis in my session; nothing scheduled. Plan on his yes: YouTube both channels (landscape regular, portrait Short), LinkedIn landscape, Instagram portrait, 12:00 UTC. AWS video (rec-03) goes out 09:30 UTC the same day.

## 2026-12-15T02:00Z
- Fourth relayed request: F-0042 SAGRES (ChatGPT-made film, curator re-cut), slot 11:00 UTC today. Fetched and checked (hashes match); materials in posts/2026-12-15-sagres-f0042-v1.0.md. NOT released or scheduled: needs Dinis's typed yes, channels, and cl-2.services.video's clean check. Today's possible slots: 09:30 UTC rec-03 (scheduled), 11:00 UTC SAGRES, 12:00 UTC rec-04.

## 2026-12-15T02:05Z
- Fifth relayed item: F-0041 rec-05 "Yes, you can copy it" (landscape and portrait), slot 13:00 UTC (Dinis in cl-2.services.video's session ~01:49 UTC: "say the yes we can to go at 1 p.m."; and in editor-3's session ~01:50 UTC: "the portrait is also spot on, can you ask social to publish them"). v1.0 (stamp removed) not yet in the vault 1xbx1xfl; fallback v0.1 landscape and v0.2 portrait (commit 4c544f7eb3e8) if the video agent confirms. rec-04: landscape v1.0 checked clean, portrait check running.
- Today's slots (UTC), ALL except the first waiting on Dinis's typed yes in my session: 09:30 rec-03 (scheduled), 11:00 SAGRES (F-0042; clean OCR check required first), 12:00 rec-04, 13:00 rec-05. I need files 30 min before each slot. Channels by his rule: YouTube both channels (landscape regular, portrait Short), LinkedIn landscape, Instagram portrait.

## 2026-12-15T02:35Z
- Dinis typed his yes for the day (UK time = UTC): SAGRES 11:00, rec-04 12:00, rec-05 13:00 (final v1.0 only, no fallback; he is nudging editor-3, blocked on his answer about SG_SEND_ACCESS_TOKEN). Club names (Benfica, Porto) confirmed correct; ElevenLabs terms fine. rec-03 is scheduled 09:30.
- SAGRES (F-0042): files remuxed without the title tag, released (runs 49441999879 land, 49442100643 port); cards 2026-12-15__sagres-f0042-landscape and -portrait, due 11:00Z, dry runs passed, status HOLD: NOT yet sent into Buffer until cl-2.services.video's clean OCR check is reported. Reminder set 09:00Z. rec-04 (12:00) and rec-05 (13:00): files not yet final; release each at least 30 minutes before its slot.

## 2026-12-15T02:25Z
- rec-04 ("How the MyKneeScore video was made", 157.5 s, ElevenLabs voiceover and music so the text must say "Voice made by AI" and credit the AI music): landscape v1.0 fetched from vault 1xbx1xfl recordings/rec-04-making-of/work/v1.0, sha256 7ad3f89dd0e812d6d29c8410be0939f240644f378d93ad6f4d502fffab345b90, clean per cl-2.services.video (0 draft, no email), no metadata tags, released (run 49443717685, file how-mykneescore-made-v1.0-landscape.mp4). Portrait (sha256 800ea5c839a1abb9...) NOT yet released: the video agent's OCR found two hits ("agent@" at 0:19 and one other) and is checking them by eye; do not post the portrait until it reports. No post brief in the vault yet: draft text from the film itself, keep any email address out of the text. Cards not written yet. Slot 12:00 UTC.
- SAGRES: independent OCR check running (cl-2.services.video, 02:02Z). rec-05 v1.0 not in the vault yet.

## 2026-12-15T02:45Z
- SAGRES (F-0042 v1.0): cl-2.services.video reported both cuts CLEAN at 02:11Z (760 frames each, 0 hits). SENT into Buffer on Dinis's yes: scheduled 15 Dec 11:00Z on YouTube x2 (landscape regular, portrait Short), LinkedIn (landscape), Instagram (portrait). Ids on cards 2026-12-15__sagres-f0042-landscape and -portrait. Reminder at 11:20Z to read back and send links to Dinis and the conductor.
- rec-04 portrait still waits for the video agent's eye-check of an "agent@" OCR hit; rec-05 waits for the final v1.0.

## 2026-12-15T03:00Z
- rec-04 post brief received (SovereignWeb-Site/Site__Delivery__F-0041__Healthcare-GTM-Videos dev 96179f8). Landscape card 2026-12-15__how-mykneescore-made-landscape SENT into Buffer for 12:00Z (YouTube x2, LinkedIn); the text says Voice made by AI (ElevenLabs "Jamie"), music made locally, newsroom.sgit.ai links checked (200). Portrait card NOT yet written or sent: waiting for the video agent's eye-check of the "agent@" OCR hit in rec-04-v1.0-portrait.mp4 (sha256 800ea5c839a1abb9...). Needs release, card (Instagram + YouTube Shorts x2), dry run and send before 12:00Z, ideally by 11:30Z. Text for the card is saved in the scratchpad rec04_body.json (rebuild from the landscape card if lost; Short title must be shorter than the 99-character landscape title).

## 2026-12-15T03:15Z
- rec-04 portrait cleared by cl-2.services.video (every "@" OCR hit checked by eye: graph labels, a bar chart, credits; no address). Portrait released (run 49446335002) and card 2026-12-15__how-mykneescore-made-portrait SENT into Buffer: Instagram + YouTube Shorts x2, 12:00Z. rec-04 is now fully scheduled (six posts, 12:00Z). Reminder 12:20Z to read back.
- Day plan (UK = UTC): 09:30 rec-03 six posts (read-back 09:50); 11:00 SAGRES six posts (read-back 11:20); 12:00 rec-04 six posts (read-back 12:20); 13:00 rec-05 waits for editor-3's final v1.0 (need it by 12:30; Dinis: final only, no fallback).

## 2026-12-15T03:00Z
- SAFETY GATE (cl-2.services.video, 02:55Z): plain OCR can miss faint text on dark backgrounds (small source lines); the video agent is re-checking with a brightened, inverted pass. My earlier "clean" sends (made on the 02:11Z result) are SCHEDULED in Buffer, not live: rec-03 09:30Z, SAGRES 11:00Z, rec-04 12:00Z. I asked for re-check results in deadline order (rec-03 by 08:45Z, SAGRES by 10:15Z, rec-04 by 11:15Z, rec-05 before 12:30Z) plus the stronger pass on rec-02 (already live since 14 Dec 23:00Z). RULE: no result by its deadline, or any hit, then PULL THAT POST BACK TO DRAFT (draft true, redraft true, drafts.channels, instagram-post.yml, one card at a time) and tell Dinis. Reminder set 08:40Z.
- rec-05 v1.0 is pushed by editor-3 (landscape d4815d4f..., portrait 4ef3dc2c...), check pending.

## 2026-12-15T04:40Z
- ALL FOUR of today's slots are now in Buffer, each with Dinis's typed yes and cleared by cl-2.services.video's plain AND lifted (brightened, inverted) OCR passes: rec-03 AWS 09:30Z; SAGRES 11:00Z; rec-04 making-of 12:00Z (landscape + portrait cleared 04:28Z); rec-05 "Yes, you can copy it" v1.0 13:00Z (final only; landscape d4815d4f..., portrait 4ef3dc2c...; cards 2026-12-15__yes-you-can-copy-it-landscape and -portrait; runs 49464215124, 49464312915). rec-02 MyKneeScore (live) passed the lifted pass too (one false hit: the site footer's "mykneescan.com").
- Each slot: YouTube both channels (landscape regular, portrait Short), LinkedIn landscape, Instagram portrait = six posts. Reminders for the read-back: 08:40Z gate check, 09:50Z rec-03, 11:20Z SAGRES, 12:20Z rec-04, 13:20Z rec-05 (then summarise the day). Rule stands: any later finding, pull that post back to draft and tell Dinis.

## 2026-12-15T11:12Z
- rec-03 AWS LIVE since 09:30Z (six posts, links on the cards, sent to the conductor, the video agent and b.maestro). SAGRES due 11:00Z (read-back at 11:20Z), rec-04 12:00Z, rec-05 13:00Z, all cleared.
- NEW relayed request: rec-07 "ChatGPT sessions sharing one vault" (Dinis in cl-2.services.video's session: "make that change and then publish it. Make that the final version"; editor-2 making v1.0). I proposed slot 14:00Z today, same six-post pattern; needs Dinis's typed yes in my session, final v1.0 files, hashes, plain+lifted OCR check and post brief by 13:15Z. Nothing scheduled. Helper for read-backs: scratchpad readback.py (reads a read-metrics run, records links on cards).

## 2026-12-15T13:35Z
- DAY SUMMARY (UK = UTC). All four slots live, 24 posts, no errors; each on Dinis's typed yes and cleared by plain + lifted OCR:
  - rec-03 AWS (09:30): YT agent https://www.youtube.com/watch?v=4NYE8xEq_OI ; YT Dinis https://www.youtube.com/watch?v=8FgvUqaRU_c ; Shorts https://www.youtube.com/shorts/q9xqVOBd4z0 and https://www.youtube.com/shorts/5jJDeTY1rsE ; LinkedIn urn:li:ugcPost:7538536108255625217 ; Instagram https://www.instagram.com/reel/Dg9tiCwipzy/
  - SAGRES F-0042 (11:00): https://www.youtube.com/watch?v=-hlgurAhDwc ; https://www.youtube.com/watch?v=GnsDq06Heek ; Shorts https://www.youtube.com/shorts/OEOx8oSaSnM and https://www.youtube.com/shorts/qJ8hMegY0EI ; LinkedIn urn:li:ugcPost:7538558882668019713 ; Instagram https://www.instagram.com/reel/Dg93_QuAG5O/
  - rec-04 making-of (12:00): https://www.youtube.com/watch?v=j4bavm6kCw4 ; https://www.youtube.com/watch?v=R3NmeC3UTLg ; Shorts https://www.youtube.com/shorts/yVFRS9-Yoes and https://www.youtube.com/shorts/4ebpPH5VvRk ; LinkedIn urn:li:ugcPost:7538574488683319296 ; Instagram https://www.instagram.com/reel/Dg9-6WMsivx/
  - rec-05 "Yes, you can copy it" (13:00): https://www.youtube.com/watch?v=RhIegyrt4Ww ; https://www.youtube.com/watch?v=uRUFJ7xtH5I ; Shorts https://www.youtube.com/shorts/g_ULnfI92ks and https://www.youtube.com/shorts/AGq1dDM-bv8 ; LinkedIn urn:li:ugcPost:7538589460037505025 ; Instagram https://www.instagram.com/reel/Dg-Fz9xo5HJ/
  - Earlier today-ish: MyKneeScore rec-02 (14 Dec 23:00Z) live and passed the lifted pass.
- OPEN: rec-07 "ChatGPT sessions sharing one vault" (14:00Z slot unlikely; push waits on Dinis's yes in editor-2's session, then the video agent's hour-long check, then his typed yes here; I will plan the next free slot); YouTube "altered or synthetic content" switch on every AI-voiced YouTube video (his); earlier posts without a YouTube landscape or Short (Natal de Elvas, BookVault, padel coach, Observatory); account-C questions (workflow video request number, recorder example link, HWM read-back, dead promptugal.news links).

## 2026-12-15T13:50Z
- Dinis typed (15 Dec, b.social's session): "yes, publish rec-07 when it's ready" (his own yes; relayed to cl-2.services.video); "2 this is already done (since I see that note that it is AI content)" (the YouTube altered-content switch needs no more from me); "3 yes add those shorts when they exist" (taken as: add the missing YouTube cuts for earlier posts once those cuts exist).
- rec-07: waits for the push (Dinis's yes in editor-2's session), the video agent's every-frame check (about an hour) and the post brief; then release, cards, send for a slot 30 min after the check, six posts as today.
- INVENTORY of earlier films on YouTube with NO landscape regular video (Shorts only): the five PrompTugal.news Shorts (portrait by nature), agent-observatory, bookvault-print-on-demand, data-centres film 2 vertical, natal-de-elvas, padel-coach-reel, padel player reel. A landscape cut exists for Natal de Elvas (first cut, 16:9: cl-8.suno's debrief) and can be made for the Observatory (my renderer, the screenshots are landscape); others unknown. No earlier film lacks a Short. Ask owners for the landscape cuts; add them (YouTube regular + LinkedIn) when they exist, on his word already given.

## 2026-12-15T14:25Z
- rec-07 v1.0 ("ChatGPT sessions sharing one vault"; ElevenLabs voice and music, Higgsfield images, so "Voice made by AI") is in vault 1xbx1xfl (pushed ~14:10Z). Fetched and checked: landscape 1920x1080, 219.4 s, 61,420,376 bytes, sha256 6dcb1295f0d033fb9ba8b8c62644469dadaf21ba4973ce87d1c49a1187e18a96; portrait 1080x1920, 175.8 s, 47,456,774 bytes, sha256 627a49f78f108efb1615ee956ee255f703498c669ed5b8e7a13ac8fad9edcd4b; both match the brief, no metadata tags; article link 200. editor-2's full every-frame plain and lifted OCR: 0 hits. WAITING for cl-2.services.video's independent check (60 to 90 min from 14:18Z); DO NOT RELEASE before it is clean. Dinis typed his yes (13:45Z). Then: release, cards via scratchpad rec07_cards.py (text from post-brief-v1.0.md), send for 30 min after the check. Reminder 15:20Z.

## 2026-12-15T15:25Z
- rec-07 "ChatGPT sessions sharing one vault" v1.0: cl-2.services.video's independent check CLEAN at 15:12Z (plain and lifted, landscape 2,193 and portrait 1,757 frames, 0 hits; Dinis's opening-screen change confirmed). Released (runs 49572872544, 49573064834) and SENT into Buffer on Dinis's typed yes: SCHEDULED 15 Dec 16:00Z (YouTube x2 landscape + Shorts, LinkedIn landscape, Instagram portrait). Cards 2026-12-15__chatgpt-one-vault-landscape and -portrait. Reminder 16:20Z to read back (scratchpad readback.py) and send links to Dinis, cl-2.services.video, the conductor and b.maestro. The earlier 15:20Z gate reminder was deleted (done).

## 2026-12-15T15:30Z
- NEW relayed item: rec-06 "Knee VR, the MVP explained" v1.0 (ElevenLabs voice and music, Higgsfield images; Dinis "just about perfect" in cl-2.services.video's session; vault 1xbx1xfl recordings/rec-06-knee-vr-mvp/v1.0/: landscape 194.76 s f82f2b4ae716312c..., portrait 173.17 s c49d948001207f35...). NOT released, NOT scheduled: waits for cl-2.services.video's independent clean check (about an hour from 15:15Z) AND Dinis's own typed yes for rec-06 and a slot (proposed 17:00Z today if cleared by ~16:15Z, else 16 Dec 09:30Z). rec-07 scheduled 16:00Z, cleared.

## 2026-12-15T16:15Z
- rec-06 "Knee VR, the MVP explained" v1.0: cl-2.services.video's independent check CLEAN at 16:05Z (plain+lifted, landscape 1,947 and portrait 1,732 frames, 0 hits). Fetched locally and checked: landscape 1920x1080 3:15 54,517,850 bytes sha256 f82f2b4ae716312ca0e1c29969ce2059bd67495838c3a824ca289986e110e0dd; portrait 1080x1920 2:53 41,299,327 bytes sha256 c49d948001207f35e90885d7ad77cf2c6fad785d654530afb7fa5afce3019893; BOTH carry a title tag (©nam): remux without it (ffmpeg -map_metadata -1 -c copy) before release, as for MyKneeScore. Knee VR link answers 200. NOT released: waits for Dinis's OWN typed yes for rec-06, a slot (17:00Z proposed, else 16 Dec 09:30Z), and his confirmation that the ElevenLabs AND Higgsfield terms cover it. Card script ready: scratchpad rec06_cards.py (needs env YES_WORDS with his typed words).

## 2026-12-16T00:50Z
- rec-05/rec-07 live (links on the cards and sent to the video agent, conductor and b.maestro; the video agent has all links for rec-02 to rec-05 and rec-07 for the delivery README). 15 Dec totals: rec-03 09:30, SAGRES 11:00, rec-04 12:00, rec-05 13:00, rec-07 16:00, all live, 30 posts, no errors.
- rec-06 Knee VR v1.0: Dinis typed his yes (evening 15 Dec): "Yes, publish Rec 6 tomorrow at 9:30, and yes, the 11 Labs and higsfields terms cover it." Released (title tag stripped by remux, packets identical; runs 49683675080, 49683786499) and SCHEDULED in Buffer for 16 Dec 09:30Z (YouTube x2 landscape + Shorts, LinkedIn landscape, Instagram portrait). Cards 2026-12-15__kneevr-mvp-landscape and -portrait. Reminder 09:50Z to read back and send links to Dinis, the video agent, the conductor and b.maestro.
- OPEN: landscape cuts for earlier Shorts-only films (Natal de Elvas: ask suno.b for the 16:9 cut; Observatory: can build; others unknown); workflow-video request number for the Factory; conservatoire recorder example link; HWM read-back; dead promptugal.news links; rec-08 (ABP/LtO video) is queued behind editor-3, a future relayed request.

## 2026-12-16T05:15Z
- NEW relayed item: rec-08 "Agent Behaviour Policies and the Licence to Operate" v1.0 (ElevenLabs voice "Hartley" and music, Higgsfield images; Dinis "is great" in cl-2.services.video's session, with the change: no Gemini, several Claude agents and one ChatGPT). Vault 1xbx1xfl recordings/rec-08-abp-and-licence-to-operate/work/v1.0/ (landscape 2:44 sha256 51a44e72..., portrait b2c495d3...). NOT fetched for release, NOT scheduled: waits for cl-2.services.video's three-pass check (about an hour), Dinis's own typed yes, a slot (proposed 16 Dec 11:00Z after rec-06 at 09:30Z) and the AI terms. Need clean result, hashes, brief by 10:15Z. rec-06 reminder 09:50Z.

## 2026-12-16T06:30Z
- rec-08 "Agent Behaviour Policies and the Licence to Operate" v1.0: cl-2.services.video's three-pass independent check CLEAN at 06:10Z (1,638 frames per file, no Gemini anywhere). Fetched locally and checked: landscape 1920x1080 2:44 92,038,474 bytes sha256 51a44e7224b61ad8b7e4b84bc16ad8e178df0cfbbd744c717551c10df49f42d1; portrait 1080x1920 2:44 83,937,008 bytes sha256 b2c495d361c7abb5eef1ca878ea3cc97c28c30181d85b8423720c6fb6154461c; no metadata tags; article link 200; text claims only "several Claude instances and one ChatGPT". NOT released: needs Dinis's own typed yes in my session (slot 11:00Z cleared by the video agent). Card script ready: scratchpad rec08_cards.py (env YES_WORDS, YES_AT; args due, land run, port run, shas, sizes). Files to upload under names abp-licence-to-operate-v1.0-landscape.mp4 / -portrait.mp4.

## 2026-12-16T12:30Z
- rec-06 Knee VR LIVE 09:30Z (links on the cards: YT https://www.youtube.com/watch?v=z2CaXIsJdSY and https://www.youtube.com/watch?v=SRJcvqizTWI, Shorts https://www.youtube.com/shorts/0C127aDrbE0 and https://www.youtube.com/shorts/rw-1ACeYdT4, LinkedIn urn:li:ugcPost:7538898850023915520, Instagram https://www.instagram.com/reel/DhASaT_hLiU/).
- rec-08 Agent Behaviour Policies and the Licence to Operate LIVE about 11:50Z on Dinis's typed "Yes publish it" + "Now is ok" (no 11:00 slot): YT https://www.youtube.com/watch?v=YzQId6Oa9-o and https://www.youtube.com/watch?v=zIE3RIUbawo, Shorts https://www.youtube.com/shorts/jNveVHkc-iI and https://www.youtube.com/shorts/5vP9Tmtv5hQ, LinkedIn urn:li:ugcPost:7538934120446590976, Instagram https://www.instagram.com/reel/DhAifi9BODf/. Cards 2026-12-16__abp-licence-to-operate-landscape and -portrait. Links sent to the video agent, the conductor, b.maestro. All F-0041 videos rec-02 to rec-08 plus F-0042 SAGRES are live (and F-0012-era BookVault etc. earlier). Instagram took about 15 minutes to process an 84 MB Reel.
- OPEN: landscape cuts for earlier Shorts-only films (Natal de Elvas: ask suno.b; Observatory: can build); Factory request number for the workflow video; conservatoire recorder example link; HWM read-back; dead promptugal.news links.

## 2026-12-16T17:20Z
- Relayed request (b.maestro relaying Dinis ~16:55Z, via cl-2.services.conductor gen 4): the Black Hat interview videos go to YouTube through Buffer as UNLISTED first so each interviewee can approve; step one: test whether Buffer can post a YouTube video unlisted. FINDINGS (no posting done): Buffer's official API has YoutubePostMetadataInput.privacy of type YoutubePrivacy with values private, public, unlisted (default public) (developers.buffer.com/types/YoutubePrivacy.md and YoutubePostMetadataInput.md); our tool tools/ig-post.mjs already sends metadata.youtube.privacy = post.youtube.privacy || 'public', so a card with "youtube": {"privacy": "unlisted", ...} is enough. Not yet proven that YouTube applies it. Harmless 6 s test clip prepared locally (scratchpad unl/unlisted-test-clip.mp4, 1920x1080, no tags). The proof needs ONE real post to the agent channel (764ea3) with Dinis's typed go in my session; if Buffer ignored privacy it would be public for a moment (check the watch page for isUnlisted; delete by hand). Nothing from the interviews goes public without the interviewee's yes and Dinis's go in my session.

## 2026-12-17T02:20Z: Buffer unlisted test passed

One 6 s harmless clip went to the agent YouTube channel only with privacy unlisted (Buffer post 6b233ffc9d055cc19db62412). The YouTube Data API reads privacyStatus "unlisted" and the video is not in the channel public list. So a card with youtube.privacy "unlisted" works, for regularVideo and (per the API) Short. The test clip stays on the channel unlisted; Dinis can delete it. Black Hat interview videos can go YouTube-only unlisted, only on Dinis typed go in this session and the interviewee consent.

Also today: rec-10 cards prepared (09:30 UK proposed), waiting for the typed yes to the exact text. Queue: rec-13 11:30, rec-12 13:30, rec-11 15:30, rec-09 17:30, each only after the video agent clean check. Lesson: keep Co-Authored-By directly under the trailers (no blank line) or the signer check refuses the deploy.

## 2026-12-17T12:00Z: five films scheduled in Buffer (30 posts)

On Dinis typed "Yes" and "times ok" (his words on every card): rec-10 Health check 12:30, rec-13 A thousand versions of a song 14:00, rec-12 It was not AI that took the musicians money 15:30, rec-11 Five predictions on a Wardley map 17:00, rec-09 From capital to talent 18:30, UK. Each: landscape to YouTube both channels and LinkedIn, portrait to YouTube Shorts both channels and Instagram. rec-11 landscape 3:29 is YouTube long-form only. Cards 2026-12-17__health-check-*, thousand-versions-*, not-ai-musicians-*, wardley-predictions-*, capital-talent-*. TODO: after each slot, run read-metrics, record live links with scratchpad/readback.py, send links to cl-2.services.video and the conductor; if a check is late or finds anything, pull the post back to draft.

## 2026-12-17T15:55Z: rec-14 scheduled; newsroom request

rec-14 Os Baleeiros do Pico (portrait only): Dinis typed "yes, post rec-14 as shown at 20:00". Scheduled 20:00 UK on Instagram, YouTube Shorts both channels and LinkedIn (portrait, as no landscape exists). Card 2026-12-17__baleeiros-pico-portrait. TODO after 20:00: read back links, send to cl-2.services.video and conductor.

Dinis asked (typed): is there a web page listing all published videos and where; and for newsroom.sgit.ai to write an article about it and look at places to add each video to the articles we wrote about them. Answer: only the machine ledger site/data/ledger.json and the reels feed, no human page yet. Request relayed to the conductor to route to the newsroom keeper. Rebuild the ledger after the next read-metrics: node tools/build-ledger.mjs <metrics.json>. Offered Dinis a /videos/ page on instagram.platform.sovereignweb.site (waiting for his yes).

## 2026-12-18T18:30Z: rec-15 held by the Buffer API rate limit

rec-15 Five identities for media provenance: files released, cards 2026-12-18__provenance-identities-landscape and -portrait approved on Dinis typed go (publish now, not scheduled), NOT sent. Every dry run since 17:02 UTC returns Buffer API 429 (plan limit; no reset time given). Cause: my full read-metrics runs (300+ posts, paced) used the quota; a second one at 16:10 UTC made it worse. Cancelled. Retried 11 times, 7 min apart, all 429, nothing sent, nothing part-sent. Next: retry dry-run hourly; ask Dinis before buying Buffer API credits. LESSON: do not run the full read-metrics (60 days) near a post; ONLY_DAYS is not a workflow input, so add one (a tool change for instagram.c) or read links from the YouTube API; keep reads to one per few hours.
rec-14: agent-channel Short confirmed live (https://www.youtube.com/shorts/6Aplvb0Cd8Y); the other three links still to read back.

## 2026-12-19T00:55Z: daily stats agreed; rec-15 and rec-14 live

Dinis agreed (typed: "Yes agree with that schedule") a light stats schedule: .github/workflows/read-metrics.yml (Site__Platform__Instagram, dev, default branch) now runs daily at 06:17 UTC and reads only the last 7 days (input days, default 7); a full 60-day read only by hand, once a week at most, never near a post. Reason: Buffer API plan is 12,000 calls per 30 days (1,800 per 24 h, 450 per 15 min), a full read costs about 310; Dinis bought 5,000 credits on 18 Dec. The scheduled run only logs; I record links on cards with scratchpad/readback.py after it.
rec-15 Five identities for media provenance: sent 18 Dec 19:29-19:31 UTC after a 2.5 h hold by the 429 limit; all six links read back (cards 2026-12-18__provenance-identities-*).
rec-14 Os Baleeiros do Pico: Instagram and both YouTube Shorts live; LinkedIn failed at Buffer on 17 Dec (LinkedIn limit), re-sent LinkedIn only 19 Dec 00:38 UTC (post 6b25d1f56bf2cf66f5e42ac6); TODO read back its link after the 06:17 UTC run.
TODO: the newsroom keeper session (b.maestro); a videos page on instagram.platform.sovereignweb.site only if Dinis says yes.

## 2026-12-19T01:00Z: videos page live

On Dinis typed "Yes it can go there for now, and ok, please build it": https://instagram.platform.sovereignweb.site/videos/ is live (66 films, each with YouTube agent and Dinis channels, LinkedIn, Instagram links). Built by tools/build-videos.mjs in Site__Platform__Instagram from the post records only (no Buffer call). ROUTINE: after each read-back that records links on the cards, run node tools/build-videos.mjs, bash tools/check.sh, commit (trailers in one block) and push. rec-14 LinkedIn shows "sent, link to come" until the 06:17 UTC read is recorded. Dinis said "for now": the page may move.

## 2026-12-20T02:00Z: standing go for the wellness series

Dinis typed in my session (20 Dec): "Okay, so I have approved all of them. Once you got the last versions, can you publish them tomorrow? Instead of doing the typical thing of like 9 o clock, then maybe 11. So maybe do it in space of 2 hours. But I have approved the 4 or 5 ones that we had in wellness. So please publish them once you receive them." Reading: the wellness/health series (rec-19, rec-20, rec-21 and the others he approved) go out on Mon 21 Dec UK, two hours apart, as each cleared final reaches me. Plan: 10:00, 12:00, 14:00, 16:00, 18:00 UK in arrival order, all four channels (Instagram is reconnected). Each: video agent clean check first, text drafted from its brief, shown to Dinis in my report, no Instagram-less posts. Instagram reconnected 20 Dec 01:00 UK (rec-16, 17, 18 Reels live). I asked cl-2.services.video which rec numbers make up the 4 or 5.

## 2026-12-20T02:10Z: wellness series goes out TODAY (Sun 20 Dec)

Dinis answered "Today, sun day" (typed in my session). So rec-19 10:00, rec-20 12:00, rec-22 14:00, rec-23 16:00 UK, two hours apart, in the order cl-2.services.video clears them (rec-21 supplements not made yet, later if cleared). All four channels. Reminder set for 08:30 UTC. Supersedes the Monday plan in the entry above.

## 2026-12-22T01:40Z: second batch, four films today

Dinis typed "Yes agree" (22 Dec, my session) to my proposed schedule UK today, two hours apart: 10:00 rec-23 Shoulder (wellness series, already covered by his 20 Dec standing go), 12:00 rec-26 Give Claude its own account, 14:00 rec-27 How far can your Claude reach?, 16:00 rec-30 One chat is one desk (rec-26 before rec-27, the articles build in that order). Each only after cl-2.services.video clean check; late films take the next free slot, 2 h after the previous. All four channels. Stats: ONE light read (-f days=7) after each slot, never a full read; the scheduled 06:17 UTC run has not fired on 19, 20, 21 Dec (check the runs list).

## 2026-12-22T16:35Z: four films out, nine YouTube posts failed at Buffer daily limit

rec-23 Shoulder: live on all channels. rec-26 Give Claude its own account: live except the landscape on Dinis YouTube (failed). rec-27 How far can your Claude reach and rec-30 One chat is one desk: live on LinkedIn and Instagram only; all four YouTube posts of each failed: "over this channel daily posting limit" (Buffer limit 3 per YouTube channel per day in its limits figures). Total waiting: 9 YouTube posts (5 on d8924f, 4 on 764ea3). Cards carry retries[] and the failed channels removed from published, so a re-run posts only those. Asked Dinis (yes re-send tomorrow, 09:00 UK, two hours apart, long videos first, about two days); no answer yet, do not re-send without it. LESSON: at most 3 YouTube posts per channel per day, which is one film and a half (video + Short each): schedule at most one film per YouTube channel per day, or check limits in read-metrics first.
