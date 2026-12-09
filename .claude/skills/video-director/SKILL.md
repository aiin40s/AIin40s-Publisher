---
name: video-director
description: Use when the user wants to plan, script, storyboard, direct or build a short video or a 3D product / brand spec ad (TikTok / Reels / YouTube Shorts, 9:16, 15-90 s), especially AI-generated video for the AIin40s channel. Turns a raw idea into a directed video - hook, script, storyboard, camera moves, captions, sound, AI-generation prompts and an edit timeline - instead of "pretty pieces with no story". Triggers on "اعمل فيديو", "سكريبت", "ستوري بورد", "فكرة فيديو", "director", "storyboard", "shot list", "video prompt".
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
- **Mode**: AI-footage, motion-graphics (code-built) or 3D product - see "Production modes".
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

**For a story short (the six steps the viral ones share - from "mr miro", a study of 17 channels / ~800 Shorts; his numbers, not ours):**
1. **Start with the most surprising thing** - the price tag, the dragon, the $95,000 cheque. No intro, no "hi guys": the first second decides.
2. **Who + what's at stake in one sentence.**
3. **The problem** - someone doubts it, laughs at it, or a rule makes it impossible.
4. **The twist** nobody sees coming.
5. **The answer at the end, as the reward** - never at the start.
6. **Loop it** - the last sentence leads back into the first, so people watch twice without noticing.
Extra rules: 35-60 s; cut any sentence that doesn't move the story; one video = one story (no "story, then a lesson"); the picture must tell the story on mute; "ask a question → absurd answer → real answer" is a reliable beat. Before posting ask: *"if this wasn't mine, would I watch it?"*

**Topic & title = a curiosity gap.** Topics that kept winning: something ordinary that caused something huge; someone everyone laughed at who turned out right; someone who found a clever loophole; the hidden reason behind an everyday thing; what normal life was really like in the past; a world with one strange rule. The viewer must have *seen, used or lived* it. Famous stories everyone knows lose. Title test: "The science behind slot machines" names a topic (no gap); "The ancient jar that warned an empire" makes you ask *what jar? warned about what?* **Friends test:** tell the idea in one line - "wait, what, how?" = make it; "oh, okay" = next idea. Timing multiplies a topic (post a few days before the holiday / launch it's about).

**Recipes (structures) that keep working** - same steps, new ingredients: "In this town, every ___" · "A world with one strange rule" (show the rule in the first second, escalate it, show what it does to people, end on a twist) · "Why the ___ that ___" · "What if ___" · "Then vs now vs the future". Take the recipe, not someone's dish.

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
- Follow the **Sound design rules** section below (measured on reference ads) and write a **sound cue sheet**: one row per cue with time, type, and the visual event it is locked to.

### 9. Edit timeline
Give the editor a step list (CapCut by default): import order, durations, transitions (prefer simple cuts / cross-dissolve; no flashy presets), where captions go, where the beat drops, export 1080x1920, 30 fps.

### 10. Self-check before delivering
- [ ] Hook works in 1.5 s with sound OFF (on-screen text alone).
- [ ] Every shot has a begin/move/hold/let-go decision and a reason for its move.
- [ ] One visual thread runs through the video.
- [ ] VO word count fits the duration.
- [ ] No text requested inside generated images.
- [ ] Ends on one line + one CTA.
- [ ] Top claim sticker + bottom CTA sticker + series label are set (see Packaging).
- [ ] Brand ads: one hero object on a journey (not a spec list), tagline + logo end card, "spec ad - not affiliated" note, signature card.
- [ ] Sound cue sheet exists: one SFX per action, drop on the reveal, steady level, quiet ending.
- [ ] 3D: preview sheet checked - product never hidden by captions, idle motion on every held shot.
- [ ] Nothing promises results that the tools can't deliver; flag anything that needs a paid tool and its rough cost.

## Production modes - pick one in the brief

1. **AI-footage mode** - shots are generated images/clips (Midjourney/Flux/Kling/Veo/etc.), assembled in an editor. Use steps 6-9 as written.
2. **Motion-graphics mode (code-built)** - Claude writes the animation itself (HTML/CSS/JS with GSAP, Remotion, or HyperFrames), rendered to MP4 (e.g. Playwright screenshots + ffmpeg, or the framework's renderer). No After Effects, no keyframes. This is what the top "Claude made this" channels actually post: kinetic typography, animated UI mockups (search bars, chat boxes, cursors, cards), fake product promos, 3D-feeling camera moves over flat layers, pixel/voxel characters. In this mode replace "generation prompts" with a **scene spec per shot**: elements on screen, their entry/exit animation, easing, duration, and the effect name from the library below. Fully editable and re-renderable - "fix this transition, lower that whoosh, hold the ending one beat longer" is just a code change.

3. **3D product mode (code-built 3D)** - the product is a real 3D model (three.js in the browser, or Blender driven by Claude through a Blender MCP), lit with an environment map, and filmed by a moving virtual camera. Text and UI stay as an HTML overlay on top of the WebGL canvas. Use it for any physical product: phone, shoe, bottle, box. See **3D product playbook**.

## Brand / spec-ad structure (learned from Riccardo Bosso's spec ads: Amazon, adidas, WhatsApp)

The best spec ads are **not spec lists**. They follow **one object on a journey**, and the brand promise is said by the journey itself:
- *Amazon (≈30k comments):* search → product card → add to cart → route lights up across a 3D city map → the box arrives and its lid "smiles" → "Everything you love. From A to Z." → logo.
- *WhatsApp:* logo ring → type a message → the bubble flies off the phone, orbits the night-side Earth, locks ("Locked end to end") → lands on the other phone → "Two blue ticks, and they're already calling." → "Message privately." + logo.
- *adidas:* one shoe, heritage line ("Born on the pitch, made for the street") → brand slogan.

Rules:
1. Pick **the hero object** (the message, the package, the shoe, the photo the camera takes) and keep it on screen through every shot - it *is* the visual thread.
2. Each feature = **one moment of the journey**, shown, not listed (encryption = a lock closing on the bubble; fast delivery = the route drawing itself). A spec number may appear, but only as a caption on that moment.
3. **VO = 5-7 short lines, 12-15 s of speech** in a 17-22 s ad. Present tense, second person, no adjectives pile-up.
4. End card: **tagline → logo → (silence) → "made by <you>" signature on black.** The signature card is your brand; reuse it on every video.
5. Spec ads of real brands: add "Spec ad - not affiliated with <brand>" on the end card (small, bottom) - every reference ad did.
6. For a phone ad the journey can be: a photo taken in the dark (camera) → it appears on the bright screen outdoors (display) → you keep shooting all day (battery) → it ends in someone's hand. Specs ride on those moments.

## Proof formats ("how it was made")

Audiences believe the result more when they see the machinery. Formats that worked:
- **Split screen, final on top / clay render below:** the finished shot above, the same shot as a grey untextured 3D viewport (Blender "Camera Perspective") below, perfectly in sync. Label: "Claude + Blender".
- **Monitor-in-the-room:** the ad plays on a monitor by a window, and the laptop in front shows the edit timeline. Top label: tool combo ("OPUS 5.5 + KATANA = 😎"); bottom sticker: "Prompt Below ⬇".
- **Screen-recorded walkthrough:** the result plays first (5-7 s), then "Here's how." and 3-5 fast steps of the real UI (connector URL, prompt typed, files generated), then the result again, then the CTA.
- **Before / after timer:** two progress bars or stopwatches ("AI Generate only: 6 re-rolls · 40 min" vs "AI Generate + AI Edit: 20 min"). Numbers make the claim concrete.

## Sound design rules (measured on 4 reference reels)

- **Tempo is slow under VO:** 74-83 BPM for narrated ads; fast (~120+) only for no-VO showcases.
- **Level is steady:** the mix stays within about ±3 dB for the whole ad. No sudden loud parts except the deliberate drop.
- **One SFX per on-screen action:** an onset every 0.5-1 s - a click when a button is pressed, ticks while text types, a whoosh when something flies, a pop/chime when something lands or a tick turns blue, a soft lock "clack". Silence between actions is fine; random SFX is not.
- **The drop = the reveal:** when the finished result/hero shot plays, the low end jumps (bass share went from ~10% to 40-50% of the energy in the reference) - kick + sub enter exactly on that cut.
- **VO on top, always intelligible:** music ducked ~8-12 dB under the voice; VO lines start on a beat.
- **End:** tagline + logo with a final hit, then 1-2 s of near-silence on the black signature card.
- Use **our own** generated sounds or royalty-free libraries (Pixabay, CapCut library). Never reuse music/SFX ripped from reference videos - copyright mutes or takes the post down.

### Real recorded sounds (Openverse + RealSFX)
- Prefer real recordings over numpy-synthesized SFX. Our CC0 library lives in `assets/sfx/` (whoosh, impact, foley thuds, riser, pop, click, chime, camera shutter, paper, wind ambience, glitch), with `catalog.csv` (types) and `CREDITS.csv`.
- Need a sound that's missing: `python tools/openverse_sfx.py search "<words>"`, then `fetch "<words>" --type <whoosh|impact|riser|pop|chime|click|camera|paper|foley|ambience|glitch> --n 3 --max-dur 4`. CC0 only, so it's safe for commercial and sponsored posts.
- Placement: write the ad's cue list as JSON (`[{"t":2.0,"type":"click"},{"t":2.05,"type":"whoosh","len":0.7},{"t":3.95,"type":"thump"}...]`); the times are already known from `render(t)`. Then either mix it ourselves, or let the RealSFX skill (github.com/Clipwing/skills, installed with `tools/install-real-sfx.sh` once the user allows it) pick, level-match and place real sounds with `from_cues.py` → `mix.py`, keeping our music bed.

## 3D product playbook (learned building the HONOR 400 ad)

- **Model:** use a real GLB model if available (Sketchfab / TurboSquid ~USD 10-50 for a phone); otherwise build a procedural one at true scale (cm): extruded rounded-rect body with bevel, back-glass plane with a canvas texture (colour gradient + logo), screen plane with a live canvas texture, raised camera island + lens cylinders + iridescent lens domes, side buttons.
- **Materials:** metal frame `metalness .9-1, roughness .15-.3, clearcoat`; back glass `clearcoat 1, roughness .3-.45`; lenses near-black with `iridescence`; screen = unlit (`MeshBasicMaterial`, `toneMapped:false`) so it glows. Light with an environment map (RoomEnvironment/HDRI) + warm key + strong rim from behind; let the rim intensity and key position drift slowly so metal always shimmers ("live" feel).
- **Make it move like a camera crew, not a slideshow:** macro on the lenses behind the hook text, spin-in reveal with overshoot, dolly into a detail, profile turn to show thickness, 360° turntable, colours as several models in a row, slow pull-back to finish. Add a tiny idle float/sway on every held shot - a perfectly still model looks dead.
- **Framing math (avoid text overlapping the product):** with a vertical FOV `f` and camera distance `d`, one world unit = `960 / (d·tan(f/2))` px on a 1920-px frame. Decide the pixel box the product must occupy (e.g. 400-1350 px when captions sit at 1440+), then solve for the product's y offset and `d`. Check a preview sheet of ~12 frames before the full render.
- **Screen content tells the story:** wake the screen from black to a photo (brightness ramp), fill it during charging, show the UI the VO talks about.
- **Render pipeline:** serve the page over local HTTP (ES modules), drive `render(t)` deterministically per frame with Playwright, screenshot JPEG at 30 fps, split frames across 3 workers, then `ffmpeg -framerate 30 ... -c:v libx264 -crf 18 -pix_fmt yuv420p` and mux the audio. Software WebGL ≈ 0.7 s/frame at 1080×1920.
- **Upgrade path:** Blender via MCP for real shadows, ground reflections and clay-render proof shots; three.js for speed and full code control.

### "Desk + window light" look (learned from the three.js "I make things move" reel)
The reel that looked most "real": one object (a sheet of paper) on a desk, low grazing camera, sunlight through a window, and a checklist whose ticks trigger effects. Recipe:
- **Put the product on a surface, not in a void.** A desk plane with a subtle noise texture, `receiveShadow`, warm fog for the far edge. Contact shadow under the product sells the realism more than any material tweak.
- **Window gobo = real moving shadows.** Directional key light with `castShadow` (PCFSoft, 2048 map), and between it and the desk an *invisible* wall with a window opening + mullions (`MeshBasicMaterial({colorWrite:false, depthWrite:false})`, `castShadow:true`). It only casts shadows: you get a lit window patch with bar stripes. Slide the wall slowly along its own plane so the light drifts; sweep it fast for a "sunlight" beat. Turn ambient down (`scene.environmentIntensity≈0.3`, weak hemisphere) or the shadows wash out.
- **Shallow depth of field:** EffectComposer → RenderPass (MSAA render target, `samples:4`) → BokehPass (focus = camera-to-product distance each frame, aperture ≈0.0013, maxblur ≈0.012) → OutputPass. Costs ~+40 % render time; worth it.
- **Checklist structure:** the product's own screen shows 3-4 benefits with empty boxes; one box ticks per beat (≈1 s at 60 BPM) and the tick *triggers* a physical effect: camera → flip over to show the lenses + flash pop; brightness → sunlight sweep + exposure lift; colours → barrel roll with colour change + 2-3 lagging translucent colour "ghost" copies (the smear); battery → bar fills, then the product launches.
- **Escalate to a second world, then come home:** at the last tick the object launches, cut on the motion to a sky with blocky clouds and giant extruded 3D letters/numbers (TextGeometry, white faces + saturated blue sides); fly the product *through* a letter's hole, white flash, land back on the desk with a thud. End frame ≈ start frame so the reel loops.
- **Layout:** black band on top with the hook in big white text, the 4:5 scene in the middle, a thin black band at the bottom for CTA + disclaimer - reads like a native "look what AI made" post.
- **Sound:** ~60 BPM soft bed at a flat level (reference: 62 BPM, loudness steady within ±1 dB), one SFX per action (pen tick on each box, whoosh on lift, shutter on flash, thud on landing, shimmer for light, riser for the battery, wind in the sky), drums drop out in the sky section and return on landing.

## Effects library (motion-graphics vocabulary)

Name the effect per shot so it can be built and reused. Names seen on the reference channel; the descriptions are our working definitions:
- **Kinetic type** - words animate in one by one on the beat; the key word scales/changes colour.
- **Live Cursor** - a mouse cursor moves and clicks UI elements as if a person is using it.
- **Typing box** - a prompt/search box types the line letter by letter ("What should we make?" → "make a…").
- **Clone Row** - a card/row duplicates into a list or grid.
- **Day Dial / Orbit Ring** - items rotate around a centre or along a dial.
- **Layer Explode** - a flat UI separates into floating 3D layers.
- **Sketch Words** - text drawn as a hand stroke.
- **Blade Slice / Paper Tear** - the frame is cut or torn to reveal the next scene.
- **Rack Focus / Dolly Zoom** - fake depth: blur shifts between layers / background stretches while subject holds.
- **Impact Frame** - 2-4 frame flash/freeze on the punch line.
- **Letter Dive** - camera flies into a letter or screen to enter the next scene.
- **Comment Drop / Voice Note / Post Wall** - social-UI elements (comments, voice notes, posts) dropping in as proof.
- **Blow Away** - text or objects scatter like dust on the exit ("let go").

## Kinetic-typography explainer style (measured on mr miro's "How to Actually Go Viral on YouTube Shorts", 14 min, 16:9)

A talking explainer with no face and almost no footage: the words *are* the picture. It holds 14 minutes on a white page.
- **Look:** off-white background (#f4f5f5), near-black heavy grotesk (Inter/Helvetica-style, 800-900), ONE highlight colour (marker yellow #ffd400) behind 1-2 key words per line, ONE data colour (blue #1f5bff) for big numbers and "good" results, red only for bad numbers. Thin line icons (people, phone, brain, bank, lightbulb). Small phone mockups show the example Shorts with their view count under them. White rounded cards with a very soft shadow hold lists.
- **Word-by-word reveal synced to the VO:** each word appears as it's spoken, entering from slightly below/right, blurred and light grey, settling sharp and black in ~0.15-0.2 s. The keyword lands last, then the yellow marker **wipes in behind it** (left→right, ~0.2 s).
- **Correct, don't replace:** when the VO contradicts something ("the secret isn't *how your video looks*"), a strikethrough draws across the old phrase, the phrase shrinks and slides up as context, and the new statement builds underneath ("it's WHAT YOUR VIDEO IS ABOUT").
- **Lists build in place (progressive disclosure):** item 1 is a big card; when item 2 arrives, item 1 compresses into a small row above it, and so on. The viewer always sees where they are in the list. Recap at the end = the same checklist ticking item by item.
- **Numbers are the drama:** big counters (3,700 subscribers → 6.8M views) count up, with a tiny bar chart beside them; before/after pairs side by side ("~150K" → "33M", "4K views" vs "24K views").
- **Chapter system:** a black full-screen title card per chapter ("STEP 2 / THE TOPIC"), and a **persistent progress bar** at the bottom with all chapter names (NICHE · TOPIC · SCRIPT · STRUCTURES · STATS · YOURS), the current one bold with a fill line. Viewers know how much is left, which keeps long videos watched.
- **Concepts as tiny diagrams:** "curiosity gap" = brain + two boxes (what you know / what you want to know) with a gap between; "view jail" = small crowd → bigger crowd → stuck at 30K; retention = a line graph with a red arrow where it drops.
- **Voice:** ~157 words/min (2.6 words/s), very short sentences, ~12 short pauses (≈0.3 s) per minute, voice only (bass share ~5% - no music bed, or nearly inaudible). Rhythm devices: question → answer ("Why? Because…"), contrast pairs ("The animation didn't change. The idea did."), proof by numbers in every claim, honest admissions ("I'll be honest… then I checked"), signposting ("Step one. Your niche."), and a soft community CTA at the end.
- **How to build it with our pipeline:** an HTML page where every word is a `<span>` with its start time from the VO transcript (faster-whisper `word_timestamps=True`), `render(t)` sets each word's opacity/blur/translate from its start time; highlight = a `::before` bar whose `scaleX` animates; strikethrough = a 3 px bar with `scaleX`; cards = flex column where older items get a `compact` style. For 9:16 Shorts: one sentence per screen, words 90-120 px, keyword marker + one icon or number per screen.

## Faceless "steps" explainer (measured on George Clicks' "How YouTube Will Change Your Life", 3:36, 16:9)
- Pace: ~141 cuts in 216 s = a new picture every ~1.5 s. Voice never stops; pictures carry no story of their own, they illustrate the last few words (says "camera" -> camera, says "bored" -> bored face).
- Hook = proof first: a real earnings screenshot + one huge word ($10K, 6 MONTHS, EVERY $100) in the first 8 s, then "here's how you can make that happen" at 0:18. The promise lands before the first step.
- Spine = numbered steps on black cards ("STEP 1", "STEP 2"), each step: what to do -> the free tool -> one honest tip. Lowers the bar ("any mic, even your phone").
- On-screen text = one or two heavy white words with a dark outline / glow, never full sentences. Chalk-style or highlighted phrase only for the moral ("Quality over Quantity!").
- Visual sources: stock b-roll, real UI screen recordings (ChatGPT typing, Audacity, Canva, upload page), logos of tools/brands, counters ticking up (views, followers).
- Second half turns from "how" to "what's next" (networking, sponsors, affiliate, outsourcing) - keeps a 3-minute video from being one long list.
- End: CTA to a specific next video, not "subscribe".
- Our version: we have no fake proof to show - use real screens of our own process (script, TTS, render, our posted videos and their real stats) and our own motion graphics instead of stock; never invent earnings.

## Animated second-person story (measured on a 14:52 animated "hidden weights" underdog story, 16:9)
- Narration in second person ("You need forty-one seconds.") - the viewer IS the hero. Short sentences, present tense, 1-2 s each.
- Cold open = the climax frozen (a 400 lb bar swinging at your neck) + one impossible number ("the band on your wrist weighs 1,000 lb"), then "Three weeks earlier...". The rest of the video pays that frame off.
- Every superhuman beat is backed by one real-sounding science fact in one line ("Bone grows where it is loaded", "a push is only as strong as your grip on the ground, and grip is weight", reaction-time / finger-snap numbers). Fact -> feat. This is what makes fantasy feel earned and keeps smart viewers.
- Setups and payoffs: plum stone flicked daily -> catches bullets; "not ready" repeated -> "I'm ready"; gold tape -> reveals the killer; countdown card ("FINALS: 21 DAYS" -> "TODAY") as the act clock.
- Recurring prop = the 1000 LB band, shown in close-up at every turn; numbers appear as in-world signs (scoreboards, plates, chalk), not captions.
- Mid-roll CTA inside the story voice: "Subscribe. It weighs nothing." - matches the theme, ~7:40.
- Pictures: a new shot every ~1.5 s (576 cuts / 892 s), lots of close-ups of hands/eyes/props, white blank-faced hero so any viewer fits in.
- Our version: original story and characters only (never their plot/hero); the stickman rig + three.js can carry a 60-90 s short of this structure; a 15-min episode is out of scope for now.

## Stats to judge a Short by (same source)
- **Stayed to watch vs swiped away** = the hook's grade; ~70/100 is a good start → if low, fix the first second.
- **Average percentage viewed** - 100%+ means people watched it all and some twice (tight script + loop push it up).
- **Retention graph** - where it drops, that sentence is boring: fix or cut it.
- New videos go to a small group, then bigger ones; many stall around ~30K views when they reach people who don't know you - only a strong hook and watch-to-the-end get past it. Don't judge an idea by a new channel's numbers (same idea: 357K on one channel, <2K on another).
- Best free lesson: sort your own videos by views, compare top 3 vs bottom 3 (first second, topic, title, length, twist).
- Make every template your own (characters, voice, edits): channels posting the same template output get demonetised; showing a real person behind the work got monetisation back.

## Hook formulas that worked

Data: @skill.stack.store, Dec 2026 - 130 videos, median ~1k views; the top 5 took ~75% of all views.
- **"Wrong question" (340k views, 2 min):** "This video went viral and everyone asks: what's the prompt? Wrong question." Contradict the obvious question in the first 7 s.
- **"What if X could make videos like mine?" (89k):** a promise + "Watch." then the proof plays.
- **Pure showcase, no talking (231k and 162k):** a polished fake product promo (one feature every ~2 s) or a 12 s UI loop. The quality *is* the hook; the caption on top carries the claim ("Claude Cooked 🔥", "No After Effects, Claude is enough 🔥").
- **List of named effects (146k, 26 s):** fast cuts, each effect shown for ~1-2 s with its name spoken - feels like a menu, drives "I want that" comments.
- **Self-proof line, always:** "This video you're watching? Made with that same file."
- **Name the enemy:** "you get slop", "pretty pieces, not a story", "not an editor, not a team".
- Short punchy VO lines (2-5 words) with heavy pauses beat long sentences.

## Packaging (how the post looks in the feed)

- **Screen-in-a-room frame:** the animation plays on a laptop/monitor filmed in a dark, warm-lit room. Feels real, hides small render flaws, and says "made on a computer by a person".
- **Top sticker caption (white box, 1-2 lines + emoji)** with the claim; **bottom sticker** with the CTA ("Skill in my bio🔗"). Same position every video = brand.
- **Series label** ("Tutorial 1", "1 Claude Skill") turns one video into a series and makes people follow for part 2.
- **Comment-keyword CTA is the growth engine:** "Comment 'Amazon' for the prompt" got ~30k comments on ~27k likes - more comments than likes. Offer something concrete (the prompt, the file, the link) for a brand-named keyword.
- **Monetisation seen:** sponsored tutorials for AI tools (Higgsfield, Buzzy, CapCut Web) built in the same formats - the spec ads are the portfolio that wins those deals.
- **Stacked CTAs:** comment keyword → DM, link in bio, pinned comment. Use a different keyword per video to measure which video drove the comments.
- Long narrative (≈2 min) can outperform shorts when every line is a hook; showcases work best under 45 s.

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
