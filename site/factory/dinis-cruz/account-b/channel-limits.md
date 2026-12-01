# CONFIRMED ON PRIMARY PAGES, 1 Dec 2026 (read by b.social; supersedes the first pass below where they differ)

| Channel | Fact | Primary page |
|---|---|---|
| YouTube | Title up to 100 characters; description up to 5,000 | https://support.google.com/youtube/answer/57404 |
| YouTube Shorts | Up to 3 minutes | https://support.google.com/youtube/answer/10059070 |
| LinkedIn video | Max 5 GB, min 75 KB; max 15 minutes, min 3 s (2 s from the mobile app); resolution 256x144 to 4096x2304; aspect ratio 1:2.4 to 2.4:1 | https://www.linkedin.com/help/linkedin/answer/a7486279 |
| Buffer video | H.264 (the most important setting; HEVC, ProRes, AV1 often fail); MP4, MOV, AVI or M4V (no WebM); AAC audio; up to 1080p, 720p fastest; bitrate ideally under 15 Mbps; max size 300 MB Instagram, 1 GB LinkedIn, 10 GB YouTube Shorts; Instagram aspect 4:5 to 1.91:1 for posts, Reels best at 9:16 | https://support.buffer.com/article/935-troubleshooting-video-uploads-in-buffer |
| Buffer cover | Thumbnails editable only for TikTok, Pinterest and Instagram (Reels) | https://support.buffer.com/article/616-uploading-and-sharing-links-to-videos |
| Instagram Reels | Aspect ratio between 1.91:1 and 9:16; at least 30 fps and 720 pixels; recommended cover 420x654 (1:1.55) | https://help.instagram.com/1038071743007909 (needs a browser to render) |
| Instagram Reels length | Help Center's "Record a reel" snippet: record and edit up to 3 minutes. Its AI support assistant says up to 20 minutes, with Reels over 3 minutes not recommended to new audiences (not an authoritative page). The 2 min 36 s tour is under 3 minutes either way. | https://help.instagram.com/ (search "reels length minutes") |
| Spotify for Creators | MP3, M4A, WAV, mono or stereo; no file size limit; keep embedded artwork and ID3 tags small | https://support.spotify.com/uk/creators/article/publishing-audio-episodes/ |

Enforced by our own tool (instagram.b read the code, not a platform page): tools/ig-post.mjs fails text over Instagram 2,200, YouTube 5,000, LinkedIn 3,000 characters; media that is not exactly one .mp4 for a Reel; metadata in the MP4 or JPEG; a JPEG over 8 MB. An MP4 may be a GitHub release asset with a sha256.

NOT CONFIRMED on a primary page: Instagram hashtag limit (sources say 30 or 5); Instagram caption limit 2,200 (our tool enforces it; not read on Instagram's page); LinkedIn text post limit 3,000 (our tool enforces it; not read on LinkedIn's page); Instagram's API maximum Reel length. Do not quote these to Dinis as platform-confirmed.

Consequence for the padel tour: Dinis's WebM files must be re-encoded to H.264 + AAC MP4 (under 300 MB for Instagram) by instagram.c's workflow; 156 s fits Reels, Shorts and LinkedIn; the portrait 9:16 cut fits Reels; the cover is the first frame unless thumbnail_offset_ms says otherwise.

---

# First pass (search summaries; read the table above first)

CORRECTION 1 Dec 2026: this note is for platform facts only. Sending is instagram.c's pipeline (see plan.md and role.md). From instagram.c's records (Site__Agent__Studio site/productions/social-posting/facts.md): Buffer there fetches media from a public URL and has no upload; GitHub's 100 MB file limit applies; nothing goes in the bottom fifth of the frame (overlays covered words on 28 Nov); YouTube Shorts only up to 3 minutes; YouTube daily limit was 2 a day until Dinis upgraded Buffer on 28 Nov (then 100 a day); the Instagram and YouTube AI labels are switched on per channel. These supersede my search-summary guesses about uploading by hand.

# Channel limits and media rules, first pass (2026-11-28T02:38Z)

Status: FIRST PASS from web search summaries on 28 Nov 2026. I have not yet opened each primary page. Treat every figure as "to confirm" before it goes into a post card. Where sources disagree I say so and give no single number.

## YouTube (Shorts)
- Title up to 100 characters; description up to 5,000: YouTube Help, "Edit video settings" https://support.google.com/youtube/answer/57404 (regular videos; third-party guides say Shorts follow the same, no Shorts-specific page found).
- Shorts length: up to 3 minutes since 15 Oct 2024 (third-party sources: Descript, CapCut); confirm on YouTube Help.
- Titles are cut off in some views (third-party guesses range 40 to 70 characters): put the point first.
- Buffer note: its article says YouTube's API is stricter than the native uploader.

## Instagram (Reels)
- Caption up to 2,200 characters; preview cuts near 125 (third-party: Sendible). Reels length sources conflict (90 s, 3 min, 20 min): CONFIRM on Instagram's own help.
- Hashtags: sources conflict (30 vs a claimed cut to 5 in Dec 2025): CONFIRM before using more than a few.
- Buffer note: Reels file under 100 MB (Buffer, "Sharing videos through Buffer" https://support.buffer.com/article/616-uploading-and-sharing-links-to-videos).

## LinkedIn (organic video)
- File 75 KB to 5 GB (LinkedIn Help, answer 85306 is the ads page; organic page to confirm: https://www.linkedin.com/help/linkedin/answer/a7486279).
- Length sources conflict (10 vs 15 minutes): CONFIRM. Post text limit not found: CONFIRM (ad intro text guidance is 150 characters recommended, 600 maximum is not stated here).
- Captions as SRT for ads; thumbnails 2 MB JPG or PNG (ads).

## Buffer (media)
- Source: https://support.buffer.com/article/935-troubleshooting-video-uploads-in-buffer and https://support.buffer.com/article/616-uploading-and-sharing-links-to-videos
- Upload from device or add media by link; the same rules apply to both.
- Codec matters more than size: avoid ProRes, HEVC (H.265), AV1, RED; use H.264 MP4.
- Length and aspect ratio limits come from each network's API.
- You cannot upload a separate cover image for a video in Buffer; you can only pick a frame from the video. So the cover frame must be IN the video (first 600 ms or a chosen frame).
- Not found: scheduling rules for these formats, and whether a link must be public; CONFIRM.

## Spotify for Creators (podcast audio), for suno.b
- Formats: MP3, M4A, WAV; mono or stereo. No hard file-size cap stated; larger files process slower and fail more on weak connections. Keep embedded artwork and ID3 metadata small. Episode artwork is added under "Additional details" at publishing. Source: https://support.spotify.com/uk/creators/article/publishing-audio-episodes/
- Not found: cover-art pixel size and limits; CONFIRM on Spotify's podcast artwork page.
- Spotify's terms bar uploading audio that belongs to someone else: so Suno licence and the ElevenLabs terms need a clear answer first.

## Consequence for Showreel 1
The cover must be a frame in the video (Buffer cannot take a separate cover). 59 s fits all three channels on the figures above, once confirmed. Keep the file H.264 MP4.
