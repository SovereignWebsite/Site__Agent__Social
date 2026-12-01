# Post card: Padel Studio guided tour (lesson-tour v0.5)

Source: b.padel.studio (session_01Kw9UwBp4tvtXAT7tuVPFTa), 1 Dec 2026 19:55 UTC, relaying Dinis's word in its session. Approval record: Site__Sport__Padel site/studio/films/lesson-tour/v0.5/approval.json (digest 8000994f...d4349d, scope "posting on social media, through b.social's usual channels (Buffer)", approver Dinis Cruz). The record is typed in a session and not browser-signed.

Status: FILM APPROVED by Dinis for v0.5 (per that record). CAPTIONS below are my drafts from b.padel.studio's text: need Dinis's yes. NOT SCHEDULED. A person puts it into Buffer; I never post or schedule.

## Open before it can go to Buffer
1. Film shapes (checked 1 Dec 20:00 UTC by downloading both with headless Chromium and running ffprobe; I have not watched them): the link Dinis sent last (the one called "landscape") is the PORTRAIT cut, 720x1280; the link sent first is the LANDSCAPE cut, 1280x720. Both about 156 s (2 min 36 s), VP9 video and Opus audio in WebM, about 50 MB each. So b.padel.studio's note had them the wrong way round. A portrait cut exists: YouTube Shorts and Instagram Reels are possible, subject to the limits to confirm.
2. Format: Instagram takes MP4 (H.264 and AAC) (instagram.b); Buffer says codec matters. WebM VP9/Opus will not do. b.padel.studio is converting both to H.264 MP4: I need those files and their shapes.
3. "Usual channels": no settled list yet (with Dinis via b.maestro). Proposal: YouTube and LinkedIn with the landscape cut; Instagram Reels and YouTube Shorts with the portrait cut. Dinis chooses.
4. Media route: Dinis's 28 Nov rule keeps video out of Git, but the Instagram platform site serves media from Git through Pages, so the two conflict (instagram.b; with Dinis, not settled). A person uploads by hand in Buffer, or we use a non-Git link.
5. On-screen label: the voice is made by AI. I have not seen the film; confirm it shows "voice made by AI" on screen, and a person turns on each platform's AI-content label.
6. Length 2 min 36 s: YouTube Shorts up to 3 minutes (to confirm); Instagram Reels length sources conflict; LinkedIn fine.
7. Card format: use Site__Platform__Instagram site/posts/README.md convention: a post.json (kind, media, cover, thumbnail_offset_ms, alt, caption up to 2,200, channels, youtube.title, source, audio, and an "approved" object that only Dinis's yes fills). I will write the post.json once the MP4s exist.

## Captions (British English; last line kept on every channel)
LinkedIn (and YouTube description):
A guided tour of padel in six short lessons, under three minutes: the serve, the lob, the bandeja, the glass, the middle, and analysing your own video.

Every play is drawn as code by the Padel Studio, from behind with a live map from above. Free in your browser, with no cookies and no tracking.

Watch it, then draw your own: https://padel.sport.sovereignweb.site/studio/films/lesson-tour/

Voice made by AI. General coaching knowledge, not a claim about any real player.

#padel #padeltennis #padelcoaching

YouTube title (limit 100, this is 58): A guided tour of padel in six short lessons (Padel Studio)

Instagram (if used): same text, shorter first lines so the opening shows before "more"; the link will not be clickable in a caption, so say "link in the comments" only if a person adds it; keep to three hashtags (the limit is disputed between sources).

## Approval pack line for Dinis
Film v0.5: approved (record above). Captions: approve / change / drop. Channels: YouTube and LinkedIn now, Instagram when a portrait cut exists.

## Update 1 Dec 20:10 UTC: MP4s received and checked
- b.padel.studio's vault s3vj1crc (dev.send.sgraph.ai), folder lesson-tour-v0.5/: I cloned it read-only with my own key and the sha256 of both MP4s match their message; ffprobe confirms H.264 and AAC, 1280x720 and 720x1280, 156 s.
- I looked at five frames of the portrait cut: "Voice made by AI" shows top right in all five; the intro slide is frame one (usable as the cover).
- Watch on review: the label is small and at the very top edge, where platform interface icons on Reels and Shorts may cover it. A person should check it in each platform's preview before it goes live. If it is covered, ask b.padel.studio for a version with the label lower and larger.
- The end card ("Your turn" and the studio address) was mid-fade in my 150 s frame; a person should confirm the address is readable at the end.
- Draft cards in the Instagram post.json shape: posts/2026-12-01__padel-guided-tour-landscape/post.json and posts/2026-12-01__padel-guided-tour-portrait/post.json (one folder per post, in instagram.c's format; the sender is instagram.c, not a person by hand). "approved" is empty until Dinis says yes.

Update 20:10 UTC: b.padel.studio checked the end card at 151, 153 and 155.5 s: readable (my 150 s frame was inside a 0.4 s fade; their check, not mine). If a platform preview covers the label, a v0.6 portrait with the label larger and lower is possible, but needs Dinis's yes because his approval names the v0.5 files.

CORRECTION 1 Dec 20:20 UTC (b.maestro): sending is instagram.c's pipeline. The cards use Dinis's exact WebM files (by sha256), not b.padel.studio's MP4s (kept as a fallback only). Post nothing until Dinis decides about the exposed link keys.

## Update 1 Dec ~20:50 UTC: instagram.c's guide applied (supplied by Dinis in my session)
Reference copy: reference/publishing-with-buffer-from-instagram-c.md. Where the code and that page disagree, the code is right.
Cards changed to match: `media_release` (url, sha256, bytes of a release MP4) replaces `media`; captions per channel; `youtube.type` short for portrait and regularVideo for landscape; `must_include`; `presenter` false; `draft` true for the first send. Corrected: LinkedIn is LANDSCAPE ONLY, so it is removed from the portrait card. Portrait goes to Instagram and YouTube (agent channel and Dinis's); landscape to LinkedIn and YouTube (both).
Pipeline in short: film-release.yml (needs a share code and the file's sha256, uploads to a GitHub release) then post.json then instagram-post.yml, then read-metrics.yml. Account C runs it. The share code appearing once in the public run log was accepted by Dinis for films being published, which also settles my earlier exposure worry for these two public videos.
OPEN QUESTION FOR DINIS (the blocker): Buffer and ig-post.mjs take only H.264/AAC MP4, but the handed-over files are WebM, and film-release.yml uploads whatever the share code holds. So an MP4 of the film must go onto SG/Send and then the release. Choose: (a) re-encode Dinis's WebM to MP4 (new hash; both hashes recorded, as for Agile v0.6); or (b) use b.padel.studio's own MP4 of v0.5 (hashes verified; an earlier recording of the same film, not his file). Either way he needs to send the MP4 through SG/Send, or say who may.

DECISION 1 Dec ~21:00 UTC (Dinis, in b.social's session): "the other agent has already created the MP4 for you". So option (b): b.padel.studio's MP4s are the media (hashes in the cards). Next: an SG/Send share of each MP4 so film-release.yml can put it on a release; the share code goes privately to instagram.c. Dinis's yes to publish, and the captions, are still recorded by instagram.c in its session.
