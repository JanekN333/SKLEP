---
name: motion-replicate
description: Replicate a person's (or child's / pet's) movement from a competitor's reel 1:1 in our own clip — measures the competitor's motion second by second (body shift, pose motion, head), builds a clean driving clip with only the moving person (competitor's background, TV picture, captions masked out), transfers the motion onto our approved start frame with Kling 3.0 Motion Control (Higgsfield `motion_control`), copies the handheld camera drift in edit, and proves the match with an overlaid motion-curve comparison. Use when the user says "ruch 1:1", "ma się ruszać tak jak u konkurencji", "skopiuj ruch", "replicate the motion", or when a generated clip looks stiff / invents motion. Works inside reel-replicate (Stage 4 Animate).
---

# Motion replicate (ruch 1:1 jak u konkurencji)

**User's rules (override everything below):** NEVER use or propose Higgsfield Motion Control (`hf_mult_motion_control`) — the user rejected it. Model order: Seedance 2.5 480p first; only if Seedance refuses or fails → Kling 3.0 (incl. Kling 3.0 Motion Control `motion_control` only with cost approval).

**COST = ASK FIRST, ALWAYS (user's hardest rule).** Before EVERY paid call (image, video, motion control, upscale, audio; retries and fallback models included) get the price (`estimate_video_cost` / `estimate_image_cost`; if a tool can't quote, say the price is unknown), tell the user, and WAIT for an explicit yes to that cost. "rób", "dawaj" or picking a frame is NOT approval of a cost. (Learned: 105 credits spent on motion control without asking.)

Goal: our person moves EXACTLY like the competitor's — same moves, same seconds, same size and speed, nothing
invented, totally natural. Talk to the user in Polish. Follow the standing rules from CLAUDE.md (frames first,
push notification, STAN.md, Miro, product 1:1, verify frame by frame).

**Never generate anything (frames or video) unless the user said so in this conversation.** Measuring and
preparing the driver clip is free and local — do it first and show the plan.

Scripts: `<skill_dir>/scripts/` (ffmpeg + OpenCV + Pillow, no other deps).

## 1. Measure the competitor (free, always)
1. Cut the part to copy (`ffmpeg -ss A -to B`).
2. Find the ROI that holds the whole person in every frame (look at a frame; add a head box too):
   `measure_motion.py reel.mp4 --roi x,y,w,h --head x,y,w,h --fps 10 --out ref`
   → `ref.json`, `ref.png` (curves), `ref_sheet.jpg` (crop every 0.1 s) + a per-second text timeline.
3. Measure the camera separately on a static object (TV frame, wall, furniture) → `cam.json`. If it moves,
   that is handheld drift — it gets copied in edit (step 5), not by the AI.
4. Read `ref_sheet.jpg` yourself and write the **motion script** in STAN.md: second by second what the body,
   head, arms, legs do (e.g. "0–1.5 s head turned slightly left; 1.5–4.5 s head turns to the TV; 4.5–10 s small
   bobbing of the head, body sways 0.5 % left/right; …"). Also the POSE (sits / stands / kneels) — the start
   frame must have the same pose, otherwise motion transfer can't match.

## 2. Start frame = same pose and framing as the competitor
The start frame (reel-replicate rules) must match the competitor's pose 1:1 at the driver's first second
(sitting child → sitting child, head turned the same way, same size and place in the frame). Send it to the
user and WAIT for approval.

## 3. Build the driving clip (free)
`make_driver.py reel.mp4 --keep x,y,w,h --start A --end B --pad 40 --out drive.mp4`
Everything except the person (+ margin) is filled with a flat dark colour: the model copies only the
person's motion, never the competitor's background, TV picture, captions, logos or other people. Same aspect
ratio as our start frame (9:16). Check one frame of it. Upload it (`media_upload` → PUT with
`If-None-Match: *` → `media_confirm` type video).

## 4. Transfer the motion (paid — quote first, wait for "yes")
Primary: Higgsfield `motion_control` (Kling 3.0 Motion Control):
`{image_id: <approved start frame>, motion_video_id: <drive.mp4 media id>, scene_control: "image", resolution: "720p"}`
- `scene_control: "image"` = background from OUR frame (always).
- Length = driver length; keep the driver ≤ the needed seconds.
Fallbacks (say which one you use and why):
- (Higgsfield Motion Control `hf_mult_motion_control` — FORBIDDEN by the user, never use or offer it.)
- If both refuse a realistic child (moderation): report it, do not reword; then image-to-video (Seedance 2.5
  480p, then Kling 3.0) with the motion script from step 1 pasted with exact seconds + "no other movement",
  and check it with step 6 — re-roll if it fails.

## 5. Camera in edit (free)
If the competitor's camera drifts (step 1.3): `apply_camera.py ours.mp4 cam.json --out ours_cam.mp4`.
If their camera is static, ours stays static (no shake added).

## 6. Prove it is 1:1 (always, before the user sees anything)
1. `measure_motion.py ours.mp4 --roi … --head … --out ours` (ROI around OUR person).
2. `compare_motion.py ref.json ours.json --out cmp` → per-second table, best lag, correlation, flags,
   `cmp.png` overlay. Verdict must be **OK** (corr ≥ 0.6, |lag| ≤ 0.25 s, no flagged second).
   Lag only → retime in edit (trim/shift the start). Flagged "WE MOVE MORE" = invented motion → re-roll or cut.
   "WE ARE FROZEN" = missing motion → re-roll.
3. Side-by-side sheet at 8–10 fps (competitor crop | our crop, same seconds) — look at every move: same
   direction, same second, same size. Plus the product check in close-up across several frames (product
   must not morph during the motion) and no extra hands / limbs / faces.
4. Write the verdict, lag, correlation and what was checked in STAN.md. Only then send to the user, with the
   `cmp.png` if they want proof.

## Notes (learned)
- Projekt 7 (dziecko przed TV): text-prompted Seedance gave the head turn but the child looked stiff — the
  competitor's child sits and keeps making tiny head/body movements all the time. Prompts can't hold that;
  motion transfer from the competitor's own clip can. Pose of the start frame must match (sitting).
- `measure_motion` position = shift against the first frame (no drift); pose motion = change vs previous
  frame after removing the shift. Different footage (dark/noisy vs clean) is compared after median
  normalisation, so look at the SHAPE of the curves, not absolute values.
- Ping-pong / looping a short clip to fill time breaks 1:1 if the competitor keeps moving — make the driver
  as long as the needed shot instead.

## Living background (always)
The person's motion is not enough: candles, fire, fairy lights, TV light etc. in our frame must keep moving
naturally for the whole clip and light the room in sync (rule in `reel-replicate` → LIVING BACKGROUND).
Motion Control output: crop each live element and check it moves; if frozen → re-roll or fix in edit with a
natural random flicker of the flame and its glow. Never extend a clip by reversing it if fire/candles are in it.

## Costs and pitfalls (learned, projekt 7)
- `hf_mult_motion_control` costs ~105 credits for a 15 s driver (estimate_video_cost works for it) — ALWAYS
  quote with `estimate_video_cost` and wait for the user's yes before running it. It kept the DRIVER's framing
  (zoomed on the fireplace, TV out of frame) instead of our start frame → unusable for a TV shot. Use it only
  when the driver has the same framing as our frame, or crop/scale the driver to our framing first.
- Kling 3.0 Motion Control rejected a masked 15 s driver with a realistic toddler ("Input was rejected", no
  reason). Report it; don't rework the input to slip past it.
- Local scripts (measure/driver/compare/apply_camera), compositing and ffmpeg are free.
