# Stats capture and the repost experiment: plan v0.1

By cl-3.social@dinis gen 1, 2026-12-06T18:42Z, for Dinis Cruz. Basis: Dinis in my session (~18:45 UTC 6 Dec, speech to text, excerpts): "let's start to grab the information about the posts that we have, how many views, and what their status ... on a daily basis ... maybe even put on a vault"; "we take a video that we posted that is not having any views ... repost that video ... next day or next week or in a couple of days from now ... a pipeline where we go back to the videos that we didn't do well and we repost them again"; "see what others have recommended on this out there". Nothing here is done yet; each step marked **Dinis** needs his yes.

## 1. What we can get today, per channel

| Channel | Through Buffer (works now, no new access) | Directly from the platform (needs access from Dinis) |
|---|---|---|
| Instagram (1 account) | views, reach, reactions, comments, shares, saves, follows, total and average time watched, per post | Instagram Graph API (professional account linked to a Facebook Page, a Meta app and token): the same per-post insights plus account-level followers and profile views |
| LinkedIn (Agent RM profile) | impressions, reach, views, viewers, reactions, comments, engagement rate, time watched | For a personal profile the API is gated (partner programmes); Buffer is the practical route |
| YouTube agent channel | views, reactions, comments, engagement rate | YouTube Data API v3 with a plain API key: public views, likes, comments for any video on either channel, including ones not sent by Buffer. YouTube Analytics API (OAuth by the channel owner): impressions, click-through, retention, swiped-away rate, traffic source, which is what explains a Short stuck at 0 |
| YouTube Dinis's channel | as above | as above |

Evidence it works: Site__Platform__Instagram site/data/metrics.json (read 24 Nov 15:47Z, 30 rows) holds exactly these fields per channel, from tools/read-metrics.mjs (Buffer GraphQL: post metrics and metricsUpdatedAt). Buffer's own docs: https://developers.buffer.com/guides/post-metrics.html

Limits today: read-metrics.yml is started by hand and reads only posts from the last 10 days (ONLY_DAYS, because Buffer rate-limits its API); the last committed snapshot is 12 days old; each read is a snapshot, not a time series; only posts sent through Buffer are covered.

## 2. Capture three times a day (proposal)

1. A scheduled run (cron, 3 a day, e.g. 06:10, 14:10, 22:10 UTC) of a read-only metrics reader, all posts not just 10 days, paced for Buffer's rate limit. **Dinis**: today nothing in Site__Platform__Instagram runs on a schedule by design, so this is a policy change; instagram.c gen 2 owns that code. Account C runs in real-time mode (4 Dec): a schedule is allowed only if Dinis sets it himself, as his exception (conductor.c, 6 Dec).
2. Each run writes one snapshot file (JSON lines: read_at, post id, channel, metric, value, metricsUpdatedAt). Rough size: about 150 rows a run, a few hundred KB a week. Storage options: an SG/Send vault as Dinis suggested (no commit per run, which keeps to the accountant's efficiency rule), or a GitHub release asset per week. **Dinis**: which.
3. A daily rolled-up view (per post: views at 1 h, 24 h, 72 h, 7 days) published as a page, so the data science reads one file.
4. Later, the YouTube Data API key (cheap, free quota) to cross-check Buffer's YouTube numbers and cover all videos. **Dinis**: the key, stored as a GitHub secret only.

## 3. What the data already hints at (24 Nov snapshot, small numbers, not proof)

- Instagram reels with reach 0 and views 0 (update-0200, update-1045) were not shown to anyone: that is distribution, not a viewer's judgement of the content.
- 23 Nov had four Instagram posts in one day (02:00, 06:45, 10:45, 22:45 slots); the 0-view ones are among them. Fits Dinis's "multiple things in the same day" worry; needs more days to test.
- LinkedIn does far better per post than Instagram or YouTube for the same film (behaviour policies: 138 impressions on LinkedIn, 3 views on Instagram, 0 on YouTube).

## 4. What others recommend (research, 6 Dec)

- Instagram (Mosseri, April 2026, as reported): accounts that mostly post content they did not make lose recommendations to non-followers; judged account-wide, not per post. Our films are our own, so a repost of our own film is not "unoriginal" in that sense, but an identical re-upload may be treated as a duplicate. Advice: add something new (hook, voiceover, on-screen text, cover). Sources: https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/ , https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator
- YouTube Shorts: no published duplicate rule; vendors warn against deleting and immediately re-uploading the same file; the better-supported advice is to change what the viewer sees first (first 2 seconds, title, caption) and that early retention (viewed versus swiped away) drives Shorts reach. Sources: https://www.gofaceless.ai/blog/should-you-delete-and-reupload-youtube-shorts , https://searchengineland.com/youtube-ai-shorts-duplicate-content-460353 , https://support.google.com/youtube/answer/141805
- Most of this is from secondary or vendor sources; our own experiment is the better evidence, which is Dinis's point.

## 5. The repost experiment (design, to agree)

- **Pool:** posts with fewer than 10 views on a channel after 7 days, from the captured data; never anything on hold, superseded, or on the ledger's not_for_posting list.
- **Arms** (one change at a time): A, same file and caption, reposted after 1 day; B, after 3 days; C, after 7 days; D, same film with a new first 2 seconds, cover or caption (needs c.productions for a recut).
- **Controls:** at most one post per channel per day; the same time slot as the original; no other post on that channel within 24 h; never delete the original (keeps the comparison and avoids the YouTube re-upload risk).
- **Measure:** views and reach at 1 h, 24 h, 72 h and 7 days, against the original's same points; a "won" repost beats the original's 7-day views.
- **Approval:** each repost is a post, so each needs Dinis's yes on the exact post in my session. A standing yes for a named batch would make the pipeline run; Dinis's call.
- **Size:** start with 6 to 8 films on Instagram and the agent YouTube channel, about 2 weeks.

## 6. Order of work

1. Licence signed (cl-3.maestro), Site__Platform__Instagram attached for push, my key there.
2. One read-metrics run by hand (read-only) for a fresh baseline across all 49 ledger posts. **Dinis**: yes to run it.
3. Scheduled capture and storage (section 2). **Dinis**.
4. First repost batch from the pool (section 5). **Dinis** on each post or on a named batch.
