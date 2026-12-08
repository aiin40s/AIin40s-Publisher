---
name: video-director
description: Use when the user wants to plan, script, storyboard or direct a short video (TikTok / Reels / YouTube Shorts, 9:16, 15-90 s), especially AI-generated video for the AIin40s channel. Turns a raw idea into a directed video - hook, script, storyboard, camera moves, captions, sound, AI-generation prompts and an edit timeline - instead of "pretty pieces with no story". Triggers on "اعمل فيديو", "سكريبت", "ستوري بورد", "فكرة فيديو", "director", "storyboard", "shot list", "video prompt".
---

# Video Director

AI can generate beautiful frames. It does not know **when to begin, when to move, when to hold still, and when to let go**. This skill is those decisions, written down. You (Claude) do not just make frames - you direct them.

The human brings **the idea and the taste**. You bring the structure, the timing, and every concrete decision.

## The four core decisions (apply to the whole video AND to every shot)

| Decision | Rule |
|---|---|
| **begin** | Open wide and quiet, OR open on the hook - never on a logo, a greeting or "in this video". The first 1.5 s decides whether they stay. |
| **move** | Every movement has a motivation (the wind, a hand, a reveal, the line being said). No random zooms. One camera move per shot. |
| **hold** | Hold still on the important thing until it *lands* (the leaf lands, the number appears, the result shows). Holding is what makes a moment feel important. |
| **let go** | End by pulling back / slowing down / fading sound. Leave on the CTA or a single strong line - not on a summary. |

## Workflow

Do these steps in order. Do not skip to prompts before the story exists.

### 1. Brief (ask only what's missing)
- **Idea** in one sentence. **Audience** (default: Arabic speakers curious about AI, Egyptian dialect).
- **Platform & length** (default: TikTok/Shorts, 9:16, 30-60 s).
- **Goal**: views, followers, comments (CTA keyword), or sales.
- **Assets / tools available**: face on camera or not, voice-over (own voice or AI TTS), which AI video/image tools, editor (CapCut by default).

### 2. One-line story
Write: *"This video makes the viewer feel ___ and then realise ___."* If you can't, the idea is not ready - say so and propose 2-3 sharper angles.

### 3. Script (voice-over + on-screen text)
Structure, with rough timing for a ~50 s video:
1. **Hook (0-3 s)** - a contrast, a surprising claim, or a question. Max ~10 words.
2. **Problem / tension (3-20 s)** - what's wrong without this.
3. **Turn (20-30 s)** - the insight / the tool / "so I did X".
4. **Proof (30-45 s)** - show it working, ideally "this very video was made with it".
5. **Let go + CTA (45-55 s)** - one line + one action ("علّق كلمة ___ وهبعتهولك").

Rules: short sentences (one breath each), spoken Egyptian Arabic unless asked otherwise, one idea per sentence, ~2.3 words/second for Arabic VO. Count words against duration.

### 4. Storyboard / shot list
Output a table, one row per shot (typically 8-15 shots for 50 s; 2-5 s each):

| # | Time | Line (VO) | Visual | Camera | Decision | Caption | Sound |
|---|---|---|---|---|---|---|---|

- **Visual**: concrete subject + setting + light + mood (e.g. "lone cherry tree, misty meadow, golden hour").
- **Camera**: one of - static, slow push-in, pull-back, pan L/R, tilt, orbit, dolly, rack focus, handheld, top-down. Always with speed (slow / medium / fast).
- **Decision**: begin / move / hold / let go.
- Keep a **visual thread** (a recurring object, place or colour) so shots feel like one story, e.g. the same tree through four seasons, the same laptop in different worlds.

### 5. Look & consistency
Define once, reuse in every prompt:
- **Palette** (2-3 colours + one accent for captions).
- **Light** (e.g. warm golden hour, soft diffused).
- **Texture** (cinematic, film grain, shallow depth of field).
- **Recurring element** and **aspect ratio 9:16**.

### 6. Generation prompts
For every shot give a ready-to-paste prompt:
- **Image prompt** (for the still / first frame): subject, setting, light, lens, style, `9:16, vertical`.
- **Video / motion prompt**: the camera move + what moves in the frame + duration, e.g. *"slow push-in, petals drift left with the wind, 4 s, cinematic, no text"*.
- Never ask the generator for text inside the image - captions are added in the edit.
- Name the tool only if the user has it; otherwise keep prompts tool-neutral.

### 7. Captions
- Max 3-5 words on screen at a time, synced to the VO.
- Highlight one key word per line in the accent colour (e.g. "it **directs** them.").
- Place captions in the safe zone (avoid bottom ~20% and right edge on TikTok).
- Optional persistent top label for the series (e.g. "Claude made this 🔥").

### 8. Sound
- Music: name the mood + BPM range; cut shots on beats at turning points.
- SFX: whoosh on transitions, soft click on UI, ambient (wind, birds) on "quiet" shots.
- Duck music under VO; let music swell at the turn and fade on "let go".

### 9. Edit timeline
Give the editor a step list (CapCut by default): import order, durations, transitions (prefer simple cuts / cross-dissolve; no flashy presets), where captions go, where the beat drops, export 1080x1920, 30 fps.

### 10. Self-check before delivering
- [ ] Hook works in 1.5 s with sound OFF (on-screen text alone).
- [ ] Every shot has a begin/move/hold/let-go decision and a reason for its move.
- [ ] One visual thread runs through the video.
- [ ] VO word count fits the duration.
- [ ] No text requested inside generated images.
- [ ] Ends on one line + one CTA.
- [ ] Nothing promises results that the tools can't deliver; flag anything that needs a paid tool and its rough cost.

## Output format

Deliver, in this order, in Egyptian Arabic (prompts in English):
1. One-line story
2. Script (VO + on-screen text, with timestamps and word count)
3. Shot-list table
4. Look sheet
5. Prompts per shot
6. Sound plan
7. Edit steps
8. What the user must decide / supply (their taste: picks between options, voice, final approval)

## Example (the reference video this skill was learned from)

Idea: "AI makes pretty pieces, not a story - a skill file makes Claude a director."
- begin: a laptop floating above clouds, a tree on its screen - wide, quiet.
- move: push into the screen; the same tree goes spring → summer → autumn → winter (visual thread).
- tension: scattered photos on a table - "pretty pieces. Not a story."
- turn: a paper `SKILL.md` on a wooden desk with lines `begin: wide, quiet. / move: with the wind. / hold: until the leaf lands. / let go: pull back slowly.`
- proof: glass panels over a mountain lake labelled SCRIPT → STORYBOARD → CAMERA → CAPTIONS → SOUND (waveform). "This whole video? Written, framed and moved by that file."
- let go: pull back over a sunset field, a phone shows the comment "director". CTA: comment the keyword.
