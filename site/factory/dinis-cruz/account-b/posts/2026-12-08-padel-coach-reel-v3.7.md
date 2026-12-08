# Padel coach reel (v3.6 preview, v3.7 final to come): materials prepared 8 Dec 2026

Status: PREPARED, NOT SENT. Waits for the v3.7 file and Dinis's typed yes on the exact text and channels.

## What the v3.6 preview is (checked 8 Dec)
- File from Dinis, dropped in b.social's session: Marcelo_-_preview-v3.6.mp4. 360x640 (a preview size), 30 fps, H.264 + AAC, 34.5 s, 1,945,781 bytes, sha256 4ae0925d010fcf1187e6f247b264a2ccfcc00562264468e407c6fdfa8960b7de, -15.9 LUFS, peak -2.7 dBFS.
- Content (frames seen): a crown logo, a ball with a flame trail, lesson cards (OVERHEADS: bandeja, "the tray"; FOOTWORK: position, Italian words on screen), a portrait card "STRATEGY DEPENDS ON THE OTHERS" with the coach's name and "Clinics for juniors and adults", then credits (Dinis Cruz; cl-2.services agents; maestro account B; infra), "Photos and video: the coach", "Music: made with Suno (AI-generated)", "Animation, backgrounds and ball effects: Higgsfield (AI-generated)", and "Made by AI (background)" labels on the AI shots.
- Dinis (typed, 8 Dec): the coach has signed the video off; v3.7 is the final.

## Layout notes for v3.7 (against the Instagram safe zone we use: text x 65-955, y 270-1250, right 120 px clear)
- The scene titles (OVERHEADS, FOOTWORK) sit at about y 245, above the 270 line.
- The end-card text runs to the left and right edges (left margin about 50 px, right inside the 120 px clear zone).
- The caption line ("the tray") and the "Made by AI (background)" label sit at about y 1520-1640, where the Reels caption and buttons cover. The label is a disclosure, so it should stay readable.
- Fix in v3.7 if easy; otherwise a person checks it on a phone. I render nothing myself.

## Text (draft, British English; to confirm with Dinis)
Title (YouTube Short, 100 characters at most): `A padel coach's reel: the bandeja, footwork and strategy (made with AI) #Shorts`

Caption (Instagram, YouTube, LinkedIn; YouTube gets #Shorts):
```
Padel, coached: the bandeja, the footwork, and why strategy depends on the others.

A short reel for a London padel coach, made from his own photos and video, with AI-made animation, backgrounds and music.

Photos and video: Marcelo Capitani. Animation, backgrounds and ball effects: Higgsfield (AI-generated). Music: made with Suno (AI-generated).

#padel #padeltennis #padelcoaching #AI
```
- Names: "Marcelo Capitani" is the credit in the film itself, which he has signed off. I ask Dinis to confirm that the post text may name him. The academy is named in the film only; the text leaves it out (no company named in text unless Dinis says).
- Voice: if the reel has any spoken voice that is AI, add "Voice made by AI." (the YouTube check needs it); if nothing is spoken, the card says speech false. Dinis to say which.
- Licence: none claimed for the Suno music.

## Plan when v3.7 lands (same route as Factory City)
1. Check the file: size, hash, loudness, frames and the layout notes above.
2. SG/Send upload (tools/sgsend-upload.py in the PrompTugal-Showreel cell clone), film-release.yml (tag films-2026-12), hash checked.
3. Card site/posts/2026-12-08__padel-coach-reel-v3-7/post.json in Site__Platform__Instagram: kind reel, cut vertical, channels instagram, youtube, youtube@d8924f, linkedin (a film with no landscape cut also goes to LinkedIn, Dinis 2 Dec), no due_at, approved words from Dinis; dry run; send; read back the links.
