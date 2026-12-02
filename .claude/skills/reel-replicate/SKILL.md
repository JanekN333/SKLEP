---
name: reel-replicate
description: Replicate a viral product reel beat-for-beat with the user's own avatar, product (or colour variant) and backgrounds — generates new start-frame images for every kept frame of the original (Higgsfield, Nano Banana Pro), lays everything out on a Miro board, then animates each shot (Seedance via Higgsfield) and stitches one finished vertical reel per background. Use after video-frame-extractor, or when the user says "replicate this reel", "swap it for my avatar/product/background", "do all the frames for background 1-5", "put them on my Miro board", "now generate all the videos".
---

# Reel replicate

**Model order (user's rule):** Seedance 2.5 480p first, Kling 3.0 only when Seedance refuses or fails. Never use or propose Higgsfield Motion Control.

**COST = ASK FIRST, ALWAYS (user's hardest rule).** Before EVERY paid call (image, video, motion control, upscale, audio; retries and fallback models included) get the price (`estimate_video_cost` / `estimate_image_cost`; if a tool can't quote, say the price is unknown), tell the user, and WAIT for an explicit yes to that cost. "rób", "dawaj" or picking a frame is NOT approval of a cost. (Learned: 105 credits spent on motion control without asking.)

Pipeline that turns the frames of a competitor reel into N new reels (one per background) featuring the
user's avatar and product. Talk to the user in their language. Keep a task list the whole time.

Requires the **Higgsfield** connector (custom connector URL `https://mcp.higgsfield.ai/mcp`) and, for the
board step, the **Miro** connector. ffmpeg for stitching. If a connector is missing, tell the user how to add it
(Settings → Connectors → Add custom connector → name + URL) and stop.

**ALWAYS VERIFY FRAME BY FRAME, VERY CAREFULLY (user's standing rule — the most important one).** No frame and
no clip ever reaches the user, the next step or Topaz without this. It saves credits and tokens; skipping it
cost whole redo rounds. For EVERY start/end frame and EVERY clip:
1. **Side by side with the competitor:** our frame next to the matching competitor frame (same size), and for
   clips our 8–10 fps sheet next to the competitor's sheet of the same seconds. Check composition, camera
   height, how big the child/person is, where it stands, light, what each hand does, and when.
2. **Product 1:1 in close-up:** crop the product ≥2× next to the product photos (front AND back view). Check
   every detail (e.g. face on the FRONT of the hood only, ears on the sides, vest + cord bow, colours). A wrong
   detail = reject, even if everything else is good.
3. **Background/props from the user's photos 1:1:** blanket pattern, fridge contents, bedding — compare with
   the user's photos; never keep the competitor's pattern or invent "local" products the user didn't ask for.
4. **Motion measured, not guessed:** count the beats (lifts, steps, turns) with a frame-difference / region
   metric over time (e.g. dark pixels under a lifted blanket) and look at full-size frames at every beat.
   "Lift and lower" means one up-AND-down per beat; check the model didn't do up…hold…down instead.
5. **Continuity:** nothing pops in from nowhere, sizes stay the same through a reveal (the child under the
   blanket = the child revealed), no clones, no morphing faces, no extra hands.
6. **Audio:** whisper on every clip (vad on) and on the final mix — invented speech removed; every VO word
   placed on its measured action frame (print a lift-vs-voice timeline and check it).
7. Write what was checked and what failed into STAN.md; fix or re-roll BEFORE showing the user. Tell the user
   honestly about anything that is still not 1:1.
Never send the user a clip you have not checked this way, and never reuse an older clip the user already
rejected just because a new one was blocked — say so instead.

**PRODUCT MUST MATCH THE REAL PRODUCT — ALWAYS, WHATEVER TOOL (user's standing rule).** Every image, frame,
clip, upscale (Topaz), composite or edit that shows the product — Nano Banana, Seedance, Kling, Topaz, ffmpeg/
OpenCV compositing, anything — gets a very careful product check against ALL product photos before it goes
anywhere. Check every aspect of the real-world look: shape and cut, colours and shades, fabric/texture (fleece,
knit, shine), every detail and its position (e.g. ogre hood: face on the front only, ears on the sides; vest +
cord bow; cuffs, zip, seams, prints, logos), proportions and true size on the person/child, how it sits and
folds, and that it stays identical through the whole clip (no morphing, no detail appearing/disappearing in
motion, nothing changed by the upscale). Crop ≥2× next to the photos (front AND back), check several frames of
every clip, not only the first. Any mismatch = reject and redo, even if the rest is perfect; never call a
frame "OK" without this check. Write the result of the check into STAN.md.

**FRAMING AND POSE = COMPETITOR'S, unless the user says otherwise (user's standing rule).** Every generated
frame copies the competitor's frame 1:1 in: camera distance and height, angle (straight-on vs side), how much of
the frame the key object takes (e.g. TV almost full width), where the person stands in the frame, and the
person's POSE (sitting / standing / kneeling / lying, which way they face, arm and head position). The user's
background only supplies the room/decor, never the framing. If the background photo is shot from far/side,
still reframe to the competitor's camera. Always pass the competitor frame as image 1 and write the layout in
percentages (edges of the TV, the person's top/bottom) plus the exact pose ("toddler SITTING on the floor with
its back to the camera" if the competitor sits). Before showing a frame, check side by side: framing AND pose
match? If not → regenerate, don't send. (Learned: projekt 7 – two rounds wasted on a far side shot and a
standing toddler while the competitor's child sits.)

**Motion 1:1 tool:** use the `motion-replicate` skill (measure → driver clip → Kling 3.0 Motion Control → camera drift in edit → motion-curve comparison) whenever a person must move like the competitor's.

**EVERY MOVEMENT = COMPETITOR'S 1:1, unless the user asks to change it (user's standing rule).** No "natural"
extra motion invented by me, Seedance or Kling: the person/child does exactly what the competitor's person does,
when they do it, how far and how fast (stands still = stands still; a sway = the same sway at the same seconds;
a head turn = same direction, same second). Before animating: measure the competitor's motion (tracking /
frame-difference of the person's region at 10 fps, plus a dense sheet) and write a second-by-second motion
script; put that script with timings into the prompt and add "no other movement". Prefer copying the motion
straight from the competitor's clip (motion-control / motion transfer) when the model supports it. After
generating: overlay our motion curve on the competitor's curve and compare sheets; anything extra (walking,
turning around, arm waving, camera moves) → reject/re-roll or fix in edit. It must look exactly like the
competitor's and totally natural.

**LIVING BACKGROUND — the whole scene is real, not a half-moving picture (user's standing rule).** Every
element that moves in real life must move naturally in every clip: candle flames flicker and sway, fireplace /
campfire fire dances and its light pulses on nearby walls and faces, fairy lights and tree lights glow (and
twinkle if they are that type), TV light changes with the picture, curtains/plants move only if there is
draught, steam rises, water ripples, snow/rain falls, pets breathe. Light from these sources must change the
lighting of the room around them in sync (flicker on walls, cabinet, the person). Nothing that should live may
be frozen while the person moves, and nothing should move that wouldn't (walls, furniture, static decor).
How:
1. Before animating, list every live element in the start frame (candles, fire, lights, TV, window) and write
   each one into the video prompt ("the two candle flames on the cabinet flicker naturally all the time, the
   fireplace fire moves, its warm light pulses on the wall…").
2. After generating, check each one: crop it and measure frame-to-frame change over the whole clip (a flame
   region with ~0 change = frozen); look at a dense sheet. Also check that light on the walls follows the source.
3. If frozen or fake → re-roll; for small elements it may be fixed in edit with a real flame/fire loop or a
   natural random flicker of the flame + its glow (never a regular blinking pattern).
4. In edits never reverse or ping-pong a clip with fire/candles/people in it (backwards flames look fake);
   loop only with a forward cross-fade or generate the full length. Freeze-frames are forbidden when anything
   in the frame should live.
Write the check (which elements, moving yes/no) into STAN.md.

**Frames first, then video (user's standing rule):** after generating start/end frames, send them to the user
(side by side with the competitor frames) and WAIT for explicit approval. Never animate any clip before the user
approved its frames.

**Phone notification (user's standing rule):** whenever you finish a task or ask the user a question, send a
`PushNotification` (short, Polish, <200 chars).

**Credits rule:** before every paid batch (images, re-rolls, videos) quote the cost (`get_cost: true` on one item ×
number of items) and wait for a yes. Never resubmit a job whose outcome is unknown — check its job ID first.

---

## Stage 0 — Inputs
Collect (ask only for what is missing):
1. **Original frames** — output of `video-frame-extractor` (`frame_NN.png`, `frames.json`, contact sheet).
   If the user only sent a video, run that skill first.
2. **Frames to skip** — e.g. "all frames except 4, 7, 8, 12, 15" (duplicates / unneeded).
3. **Avatar** image (person who replaces the original creator).
4. **Product / colour variant** image (what replaces the original product; pet/prop included if shown).
5. **Backgrounds** 1…N (rooms etc.). Each background = one set = one finished reel.
6. Optional: on-screen hook text / CTA to use, language of speech.

If the avatar or backgrounds are missing, do NOT start casting on your own — ask first:
"I don't have an avatar/backgrounds yet — will you send your own, or should I run reel-casting
(pick a better avatar and backgrounds than the competitor's)?" Run `reel-casting` only if the user chooses it.
If the user asks for better ones than the competitor, that counts as choosing casting. If a `casting.json` exists, use its media_ids (avatar + extra angles,
backgrounds, store variants) directly and skip uploading those references.

Upload every reference to Higgsfield yourself: `media_upload` → PUT bytes with curl → `media_confirm`
(or `media_import_url` for web links). Keep a table `ref → media_id`.

## Stage 1 — Plan the sets
- Look at every kept frame and name its beat (e.g. 01 shocked hook, 02 cup drop, 03 whip pan, 05 product rack,
  06 cradling the pet, 09 zipping with pet's face in the hole, 10 peek close-up, 11 head out, 13 profile,
  14 seated petting). Keep the original frame numbers.
- Split beats into **store/hook beats** (the original retail location) and **room beats** (user's backgrounds).
- Retail hook beats: the user's backgrounds are usually rooms, so give each set its own believable store
  variant unless the user sent store photos — e.g. set 1 = original clothing store, 2 = superstore,
  3 = department store, 4 = boutique, 5 = pet-supply / category store. The product display in the store must be
  the user's product.
- Numbering: `set × 100 + frame` → 101, 102 … 205 … 514. Title format `S3-09 zip + dog in hole`.
- If a reference frame shows a beat the original only implies (e.g. pet climbing into the pouch, an extreme
  close-up), you may add it as `(new)` — say so.
- Tell the user: number of sets × beats = total images, model, cost estimate → wait for OK.

## Stage 2 — Generate start frames
Model: `nano_banana_pro` (or best image-edit model from `models_explore` if unavailable), `aspect_ratio: "9:16"`.
Per image pass as medias: the **original frame** (composition/pose/camera reference), the **avatar**, the
**product**, and the **background** (room beats) — check the model's media roles with `models_explore`.
Use `generate_image_batch` (≤12 per call, all sets in parallel), then `jobs_wait`, then ONE
`show_generation_by_ids` with all job IDs (≤60 per call).

Prompt skeleton (fill per beat — see `references/prompts.md`):
> Recreate the reference frame exactly — same camera angle, framing, lens, pose, hand positions, expression and
> action — but: the person is the woman from the avatar reference (identical face, hair, skin tone); she wears /
> holds the product from the product reference (identical colour, fabric, details, logo; true real-world size);
> the setting is [background reference / store variant]. Vertical 9:16 smartphone photo, natural light,
> realistic skin texture, no text, no watermark, correct finger count.

**Self-QA before showing** (open the results and look): same face as avatar in every set (spot-check at least
one hook + one room shot per set), product colour/details faithful, pet/prop present where the original has it
(e.g. pet's face *in* the hole, not an empty pouch), camera angle matches the original frame, no extra fingers,
no warped text. Re-roll failures yourself (one at a time, tell the user which and why) — if the miss is
systematic, fix the prompt for all sets.

Report like:
> All 60 frames are in the gallery above, no failures. Each set now has 12 beats, numbered by the last two
> digits: 01 shocked hook, 02 cup drop, 03 whip pan, 05 product rack — all in-store — then in the room: 06 …, 14 ….
> What I locked down this round: … Set guide: 100s = clothing store + city-view bedroom, 200s = superstore +
> mountain bedroom, …
> Go through the gallery — if any single frame is off, give me its number and I'll re-roll just that one.
> When you're happy, tell me which set(s) to animate and I'll match each clip's motion and duration to the original.

## Stage 3 — Miro board (always)
Board name: **AI Video Dropshipping** (find it with `board_search_boards`; create if missing; one project =
one new area/frame on it). Layout (see `references/miro-layout.md`):
- Row 0: the original reel's frames with their numbers + timing.
- One row per set (row label 1…N), beats left → right in reel order, each image titled `S{set}-{beat} {name}`.
- Under the rows: two columns **Hook 0-4sec** and **brolls 4-16 sec**, the hook prompt (from
  `references/prompts.md`, filled in) and one sticky per b-roll clip with action + length
  ("First B-roll Clip: … actual clip is 3–4sec").
Upload images via `image_get_upload_url`/`image_create` (or URL). Give the user the board link and say:
"remove frames you don't want, tweak the b-roll descriptions, then tell me to generate the videos".
Offer to rewrite their b-roll descriptions into stronger motion prompts.

## Stage 4 — Animate
**Motion 1:1 with the competitor (user's top complaint: "a totally different or much weaker move was made").**
Before writing ANY video prompt:
1. For every shot, watch the competitor at 8 fps (`ffmpeg -ss <a> -t <len> -i reel.mp4 -vf "fps=8,scale=200:-1,tile=8xN"`)
   and write a motion script in STAN.md: who moves, which body part, direction, how big/fast, camera
   (handheld/static/POV/whip-pan, who holds the phone), with timestamps ("0.3 s right hand lifts cloth 10 cm,
   0.6 s drops it; 2.9 s yank to the right…"). Copy energy too: if they jump/fall/flail, ours must as well.
   Also write the **shot sheet** per shot (user: "ruch, ujęcia, sposób ujęć, ustawienie, światło, cienie – wszystko"):
   shot size (close-up / waist / full body), camera height and angle (low from below, eye level, high), lens
   (selfie wide-angle, normal), distance, where each person stands in frame, light direction + hardness + time
   of day (low sun from left, hard shadows, overcast soft), shadow direction, colour/white balance, sky. Use it
   for the START FRAMES too (Nano Banana prompt + competitor frame as reference), not only for the video.
2. Put that script into the prompt with the timings, plus the competitor frame as an `image_references`
   when the layout matters (camera height, who stands where).
3. QA: put our 8 fps sheet next to the competitor's for the same shot; if the move is weaker, different or
   in the wrong place, fix the prompt and re-roll before showing the user.
Trigger: user says they've selected frames / "generate all the videos" (often with a screenshot of the board
and the original reel re-uploaded). Read the board (`canvas_read_as_svg` / `board_preview_read`) to get what
survived, the hook prompt and every b-roll note. Re-watch the original reel (frames.json durations) to match
pacing. Decide clip split per reel yourself:
- **Hook** = one continuous 4 s shot: start frame = shocked frame (01), end frame = product-rack frame (05),
  prompt = the hook template (gasp line → point → whip-pan with motion blur → payoff on the product display →
  hand grabs one). Native audio ON (gasp + store ambience only, no music/SFX).
- **B-rolls** = one clip per note, start frame = the matching kept frame, duration from the note
  (generate the model's minimum length and trim, e.g. 4 s → 2 s).
Model: **`seedance_2_5`** (user's choice; check durations/resolutions with `models_explore`). 9:16, audio on.
Medias: `start_image` (and `end_image` for the hook) with a job_id of the approved frame; leave `mode` out —
Higgsfield switches to `omni_reference` itself when images are attached. Durations 4–30 s.
**Cheap test first:** one set at `480p` (≈12 kr / 4 s, ≈15 kr / 5 s; 720p ≈28 kr / 4 s), then remake the
winner at 720p/1080p (or use `draft: true` and finalise the draft at 1080p). Quote total cost first.
Measured prices (Plus plan): 4 s = 12 / 28 / 64 kr, 5 s = 15 / 35 / 80 kr for 480p / 720p / 1080p.
`upscale_video` (provider `topaz`, 1080p, 9:16) has no cost preflight but cost **3 kr for a 5 s clip** (balance
diff) — sharper edges, smoother skin, it cannot recover detail lost at 480p and outputs 24 fps. Never publish
plain ffmpeg-scaled 480p; export the final reel at 1080x1920 (`--size 1080x1920`).
Submit all sets with `generate_video_batch` (≤12 per call), `jobs_wait` (clips take ~5–8 min), one
`show_generation_by_ids`. While clips render, prepare the voice-over (below).
- If a submission comes back with a **preset recommendation instead of a job**, decline it and resubmit the
  same direct request (say "N submissions got intercepted by a preset recommendation — declining and resubmitting").
- If a clip gets a **content flag** (common with kids: Seedance marks realistic toddlers "nsfw"), do NOT reword
  the prompt to slip past moderation. Report it honestly; the same frames + same prompt may be run on another
  model the user accepts (Kling 3.0 `kling3_0` with start/end image worked for the toddler shots).
- Frame-check at least the hook of set 1 (extract a few frames with ffmpeg): whip-pan lands on the rack,
  hand grabs the product, face stays the avatar.

## Stage 5 — Stitch & deliver
Download clips (`curl -L -o`), contact-sheet each one (`ffmpeg -vf fps=2.4,scale=200:-1,tile=6x2`) and check
motion, product print and that nothing animates that must not (printed faces, logos). Then per set:
```bash
python3 <skill_dir>/scripts/stitch_reel.py reel_set1.mp4 s1_hook.mp4 s1_b1.mp4:3 s1_b2.mp4:2 s1_b3.mp4:2.5 s1_b4.mp4:2 \
    [--vo countdown.mp3 --vo-at 0]
```
`:N` keeps the first N seconds — choose N so the best part of the clip is inside it.
**Voice-over (ElevenLabs, when the user wants a spoken hook):** `creative_list_voices` (language + age filter),
`creative_generate_speech` with `eleven_v4` and audio tags, e.g.
`[excited whisper] Trzy... [whispering, giggling] dwa... [shouting excitedly] JEDEN!` (2 takes ≈ 83 EL credits each).
Find word timings with `ffmpeg -af silencedetect=n=-35dB:d=0.15` and pick the take whose key word lands on the
visual beat (e.g. "JEDEN" at the blanket pull ≈ 2.6 s); mix with `--vo`. You cannot listen — tell the user to.
Deliver N stitched reels (~16–17 s, 720×1280) + individual clips, and a summary:
> All done — 25 clips generated with Seedance and delivered as 5 stitched reels (one per set, ~17s each, 720p 9:16
> with native audio). How each reel is built: hook = …; then the four b-rolls follow your notes: … (trimmed to 2s) …
> One hiccup handled: … If any single clip needs a re-roll (e.g. "set 3, zip clip") — just say so. I can also drop
> the reels or the individual clips onto your Miro board.
Optional: upscale/finalise chosen reels at 1080p (ask, costs credits); voice-over with ElevenLabs if asked.
Final edit (text overlay, music, transitions) is usually done by the user in CapCut — offer the hook text/CTA.
Do not leave deliverables inside the git repo (no stray `output/` folders); keep them in the scratchpad and send them.

## MANDATORY pre-flight check before EVERY paid video generation (user's rule: don't waste credits)
Run these on the start + end frames yourself, fix anything that fails, and only then quote the cost:
1. **Background identical:** diff start vs end frame on sky/mountains and table/floor (mean abs diff, should be
   ~0-3/255 outside the parts that really change). If not, composite the changing part onto the start frame.
2. **Colour identical:** mean RGB + std of the static regions equal (±2); else colour-match before generating.
3. **Feet / contact points:** every person stands/sits exactly above their own shoes, hands on surfaces, nothing
   floating; same shoe positions in both frames.
4. **Product fidelity:** close-up of every face vs `product_ref_strip.jpg` (design per person, no swaps, no
   grey eye panels where goggles were asked for; real eyes visible if no goggles).
5. **People:** no duplicates, no extra/missing people, natural head size, hats/goggles placed right, light and
   shadows match the scene.
6. **Timing plan:** write the beat timeline (e.g. hold 0-2.0 s, action 2.0-2.5 s, hold, cut) against the
   voice-over / competitor rhythm before prompting; plan the cut so there is no dead stop-frame.
7. **Prompt:** static camera if the shot is static, ONE action, "no speech", every person's still-ness spelled out.
After generation always: 8 fps sheet (heads/hands), per-frame background diff + sky colour, whisper on the clip
audio (replace any invented speech), then sync the VO to the real action frame. Report the checks to the user.

## Practical notes (learned in real runs)
- **Ask for the brief first, then build the Miro plan before spending anything** (user's preference): original
  frames, materials (product, avatars, background), shot plan with empty start-frame slots, hook prompt,
  audio/cost box. Generate only after "akceptuję".
- **Localisation:** for a Polish audience add Polish accents on request (flag as a cape, white-eagle scarf,
  highlander plaid blanket, oscypek + mulled wine, parzenica sweater, góral hat) and replace foreign text on
  clothes (e.g. "St. Moritz") — say it explicitly in every prompt, the model copies text from avatar photos.
- **Night background but product must be visible:** offer day vs evening; a night reference can be used as a
  *place* reference with "on a bright sunny day".
- **Avatar photos of real people:** say once that using a real person's face in an ad without consent is risky;
  the user decides.
- **Product with a printed face/graphic** (balaclavas, T-shirts): pass each product variant as its own reference
  (a collage gives cartoon results), say "photo-real print on fabric, NOT a cartoon mask", and in video prompts
  "the printed face is fabric and never animates, blinks or talks". Check where accessories sit (goggles over
  the eye panel, not on the forehead).
- **User's standing rules for masked characters** (apply in every image and video prompt):
  1) a balaclava with a see-through eye panel and NO goggles must show the wearer's real eyes through the panel
  ("the wearer's real human eyes are clearly visible through the sheer grey mesh eye panel") — never a blank
  panel; 2) characters do not bob, nod or shake their heads in any scene (say "heads stay still" in video
  prompts); 3) head + mask + hat in natural proportion to the body (no oversized heads), hats sit low on the head;
  4) **never two identical people in one clip** — the model likes to clone a face (same eyes, brows, skin, age)
  onto several people, very visible through eye openings. Give every character a distinct description (eye
  colour, brows, age, skin tone, build) in every prompt and check eyes side by side in QA; reject clones;
  5) **lighting must match the scene**: the product is lit by the same light as everything else (sun direction,
  shadows, white balance, exposure) — darker in shade, brighter in sun; it must not look pasted in, over-bright
  or flatly lit. Write it into every prompt ("lit by the same sunlight as the scene, matching shadows and colour
  temperature") and check it in QA.
- **NO EXTRA MOVEMENT unless the user asks for it** (hard rule): characters do exactly the one action in the
  brief and nothing else — no head shaking/nodding/bobbing, no waving or flapping arms/hands, no fidgeting,
  trembling or random gestures, no "dance-like" filler. Seedance invents idle motion when a prompt lists several
  verbs or words like "energetic / lean / move / bob" — write ONE calm action with a timeline, everything else
  "holds still", e.g. "they hold the pose completely still, only the flag moves in the wind". Prefer locked-off
  or very gentle handheld camera. QA video at 8 fps on the heads and hands (contact sheet of the head area) —
  2 fps sheets hide shaking. Reject and redo clips with jitter before showing them to the user.
- **When unsure, ask the user** (look, motion, which design, colours…) instead of guessing — they prefer a quick
  question to a wasted generation.
- **Product-fidelity QA is mandatory and done in close-up:** crop every masked/printed face at ≥2× and put it
  next to the product photos (a reference strip) before accepting a frame. Thumbnails hide wrong prints.
- **Fixed design-per-character map** (write it on the board) and name it in every prompt, e.g. "orange jacket =
  image 2 toothless; black jacket + flag = image 3 grumpy with cigarette, NO mustache; navy hoodie = image 4
  mustache". Always pass ALL product photos plus one approved close-up frame as the "eye/rim look" reference.
- **"Edit, change only X" drifts other people** in group shots (each edit re-renders everyone). If an edit fixes
  one person but breaks another, don't re-roll again: the edit keeps the layout pixel-aligned, so composite the
  correct heads from the two versions with Pillow (feathered ellipse mask, check alignment with a diff image),
  upload the composite (`media_upload` → PUT → `media_confirm`) and use that media_id as the start frame. Free.
- When eyes must show through a see-through eye panel, say "THICK BLACK OVAL RIM around the eye opening, the
  wearer's real eyes inside it" — "no goggles / eyes visible" alone makes the model drop the mask entirely.
- Group shots from far away (full body) lose print fidelity; prefer knees-up framing for 3–4 people.
- **No POV hands by default:** don't put the filmer's hands/sleeves in the foreground unless the user wants it.
- **Continuity:** for the hook end frame pass the approved start frame's job_id as reference image 1
  ("keep the same place, table, people…") — start/end then animate cleanly.
- **Fixing one detail:** re-roll with the rejected frame's job_id as reference image 1 + "edit, keep everything
  the same, only change X" (2 kr, the rest stays identical).
- Higgsfield may show `nano_banana_2` as the model for `nano_banana_pro` jobs — the cost matches the quote.
- A batch item may fail with "Out of credits" while the balance is fine: no job was created, so resubmit just
  that item.
- Seedance often makes a "dance" too subtle at full-body distance — describe big, concrete moves and frame
  closer (knees up) for dance b-rolls. Very fast reveals can happen between two frames — describe the pull
  as "over 0.5 s" if it should be visible.

### Hook countdown sync (learned)
- Measure the competitor hook first (whisper word timestamps + 6 fps sheet): e.g. "three" 0.0 s, "two" ~0.9 s,
  "one" ~1.6 s, cloth pulled ~2.9 s, reveal held ~1.3 s, cut. Copy that rhythm; ~0.9-1.0 s between words.
- Generate the hook video FIRST, find the frame where the pull starts (8 fps sheet), then place the voice-over so
  the stressed "JEDEN" starts on that frame. Cut each word out of the VO take (drop giggles/pauses between words).
- Seedance invents speech ("Cześć!") even with "no speech": transcribe the clip audio and replace speech parts with
  a loop of its own quiet wind. Trim the hook ~1.2 s after the reveal - no dead stop-frame.
- Colour jump: an end frame retouched separately has another grade, and Seedance shifts the whole picture
  towards it mid-clip (washed sky, redder). Measure mean RGB of the sky per frame; fix with
  `scripts/match_grade.py` (no new generation), or colour-match the end frame to the start frame BEFORE generating.
- **End frame background must be pixel-identical to the start frame** (sky, mountains, table, shoes). If the end
  frame came from separate edits, Seedance re-renders the whole background mid-clip (mountains change shape, the
  shot seems to zoom, sky streaks). Fix before generating: diff the two frames, mask only what really changes
  (cloth, people), colour-match that part to the start frame on a ring around the mask, and paste it onto the
  start frame with a feathered edge.
- **Realism of a reveal:** never stack edits/composites on the people (looks like slop). Generate the END
  frame (people revealed) in ONE pass with strong realism wording (knit fabric folds, real goggles with
  thickness/reflections, same sun + shadows, no HDR), 2-3 variants; then derive the START frame from it
  ("one moment earlier, covered by the blanket") and lock its static background to the end frame with a
  horizontal band mask. Teasing bounces on each count ("lift ~20 cm and drop" with explicit seconds) work in
  Seedance 5 s; then place each VO word on the measured bounce/pull frames.
- **Behaviour = the competitor's:** before prompting a scene, make a 3-4 fps sheet of that part of the original
  and write down exactly what each person does (hands, steps, camera move, timing) - copy it, adding nothing.
  The scene-cut extractor misses in-shot beats (e.g. a celebration dance on the same slope): always scan the
  whole reel densely once and add missed beats as `frame_XXb_*.png`.
- Product props (skis, jackets) get the market accents the user asks for (PL: white skis with red POLSKA +
  eagle; small eagle patch on one jacket; a small flag in the background) - subtle, never dominating.
- **Prompt with surgical precision (user rule):** in every frame prompt spell out hands (both hands? which hand
  holds what, five fingers), exact camera height/angle copied from the competitor frame, each person's outfit +
  design, printed details stay flat (printed cigarette is NOT a 3D cigarette), product specifics (mesh eye oval
  with black rim, printed goggle band on design A, brown stitched hem), real goggles over the fabric, light
  direction. Missing any of these cost re-rolls before.
- **Pacing 1:1:** measure the competitor's hard cuts (`select=gt(scene,0.12)` + frame-diff peaks, then a 8-10 fps
  sheet to tell cuts from whip-pans) and cut our clips to EXACTLY those durations; generate 4-5 s clips and trim.
  Also note WHO holds the camera in each shot (POV, friend, selfie with the arm in frame, tripod) and copy it.
- Feet: check that every seated person is directly above their own pair of shoes in start AND end frame. If the
  model keeps the wrong layout, cut the people out (rembg u2net_human_seg), make a clean plate (people removed),
  paste them shifted over their shoes, then one Nano retouch pass to blend; re-paste details it loses (goggles).

### Miro mechanics
- **Update the board automatically after EVERY change** (new frame, new clip, new prompt, new decision) without being
  asked — the user must never have to remind you. Miro tools are pre-allowed in `.claude/settings.json`.
- Load `canvas_get_canvas_composer_skill` (no step → `design` → `dsl`; the dsl reply is long, read it from the
  saved file with jq). Frames: `<g data-frame>` + background rect; children use frame-relative coords.
- Images: `image_create` with `image_url` (Higgsfield result URLs are public) and `moveToWidget=<frameId>`;
  x/y = image **centre**, relative to the frame. For many local images build one composite strip with Pillow
  and upload it once (`image_get_upload_url` → curl PUT → `image_create(token)`).
- Swapping an image via `canvas_update_from_svg` `href` resets it to natural size (and moves it, the centre is
  kept). Fix in two more updates: first `width` only (height follows the aspect, never send `height`), then
  `x`, `y`, `width` again so the top-left lands back in its slot.
- When a frame grows, move the frames below it (update the frame `<g>` with `data-frame` + its rect).
- Deleting widgets needs the user's OK; to replace, prefer swapping `href` on the existing image (only public
  https URLs work — Higgsfield `d2ol…` upload URLs are rejected; then place a new image on top via upload token).
- Never send several `canvas_update_from_svg` calls in parallel for the same widgets — they conflict.
