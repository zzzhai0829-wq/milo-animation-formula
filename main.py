#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Entry for make.fun bounty "Scene-Locked: The Milo Animation Formula"
(u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

What this program does:
  * prints the complete formula (prompt template, workflow, tool chain and
    settings, scene-by-scene application) to stdout;
  * writes the judged text -- the same formula condensed to fit the gate
    (UTF-8, 1 to 1000 characters) -- to /output/entry.txt.

Deterministic: no input, no randomness, no timestamps, no network.
Run it twice and both runs print and write byte-identical output.
"""

import os
import sys

# The judged text: the formula condensed to fit the gate (1-1000 chars).
ENTRY = """MILO: Orange Cat, Rain Lantern. LOCK, verbatim every shot: Milo, small orange tabby kitten, round face, big amber eyes, white chest/muzzle, pink nose, dark-orange striped short tail, 3D Pixar fur, head 1/3 of body. PROMPT: [LOCK]+action+place+light+camera+style; NEG no 2nd cat/text/warped paws.
FLOW: ref sheet front/side/back, seed locked > 8-shot board > i2v fixed seed 5s 24fps > upscale > grade > mix > lock-check/shot.
TOOLS: Midjourney/Flux stills; Kling 2.1/Veo 3 i2v, seed 7, 24fps, 1080p; Topaz 4K; DaVinci grade.
SCENES: S1 rain street, Milo under eaves; S2 puddle reflects lantern glow; S3 first lantern lights; S4 carries lantern, rain eases; S5 light paints wet cobbles; S6 lantern held high, street wakes; S7 windows answer; S8 finale: glow, Milo asleep beside it, rain stops.
SOUND: rain -18dB always; hum 60Hz; music-box A minor, same motif; soft mews only.
CHECK: same LOCK/seed/palette (rain #2B4A6B, lantern #F5A623), rain density, glow grows/shot, stripes match ref."""

FORMULA = """THE MILO ANIMATION FORMULA
Milo the Orange Cat and the Rain Lantern - a scene-locked formula a studio can hand to a model.

0. HOW TO USE IT
Run top to bottom. Never rewrite the LOCK block. Every shot prompt is the TEMPLATE with the LOCK pasted verbatim first. One fixed seed, one palette, one sound bed for all 8 shots. If a shot fails the lock-check, regenerate that shot only - never loosen the lock to fit a drifted frame.

1. STORY ARC - 8 SHOTS, RAINY STREET TO LANTERN GLOW
S1 First rainy street - Milo alone under the eaves, rain, cold blue night.
S2 Puddle reflection - Milo sees the lantern shop's glow in a puddle.
S3 First lantern lights - the shopkeeper lights one paper lantern; amber spreads.
S4 Milo carries the lantern - rain eases as he pads down the lane with it.
S5 Light paints the wet cobbles - amber reflections follow his steps.
S6 Lantern held high - the street wakes; windows open.
S7 Warm windows answer - every window glows back, street turns gold.
S8 Finale, lantern glow - rain stops; Milo curls asleep beside the lantern, its glow the last light.

2. CHARACTER LOCK - MILO DESIGN BIBLE (paste verbatim in every shot)
Milo, a small orange tabby kitten, round face, big amber eyes, white chest and muzzle, pink nose, dark-orange striped short tail, soft 3D Pixar-style fur, warm amber coat, kitten proportions with head one third of body, gentle curious expression, never angry, never photorealistic, never a different breed.

3. PROMPT TEMPLATE
[LOCK] + [action, one verb phrase] + [place: rainy old-town street at night, paper lanterns, wet cobblestones] + [light: cool blue rain light vs warm lantern amber] + [camera: lens, move, framing] + [style: soft 3D animation, cinematic, shallow depth of field, 24 fps] + NEGATIVE: no second cat, no text, no watermark, no warped paws, no extra limbs, no changing stripes, no photorealism.

4. SCENE-BY-SCENE SHOT PROMPTS (each 5 s, 24 fps)
S1: [LOCK] sitting under wooden eaves, rain falling in sheets, looking up at grey sky; wide shot, 35mm, slow push-in; cold blue moonlight, no warm light yet; sound: rain only.
S2: [LOCK] crouched at a puddle, amber lantern glow reflected, ears perked; low angle, 50mm, static; blue rain + one amber reflection; sound: rain + first faint hum.
S3: [LOCK] watching a paper lantern ignite in the shop doorway; medium shot, 35mm, slow tilt up; amber bloom grows from the lantern; sound: hum rises, music-box motif enters.
S4: [LOCK] carrying a small paper lantern by its handle, trotting down the lane; tracking shot, 35mm, camera walks with him; rain thinning, amber pool around him; sound: motif + soft paw steps.
S5: [LOCK] pausing, lantern light painting wet cobbles gold; overhead-to-low crane, 28mm; amber reflections multiply; sound: motif full, rain softer.
S6: [LOCK] raising the lantern high on hind legs, street waking; low heroic angle, 24mm, slow rise; windows begin to glow; sound: motif + distant chimes.
S7: [LOCK] among glowing windows, neighbours' lanterns answering; wide establishing, 35mm, slow pan; street turns gold; sound: motif + warm chimes, rain nearly gone.
S8: [LOCK] curled asleep beside the lantern, its glow the last light; close-up, 85mm, static, slow fade; warm amber only, rain stopped; sound: hum + motif lullaby, then silence.

5. WORKFLOW (7 steps, no guessing)
1 Reference sheet: front/side/back + 3 expressions of Milo, Midjourney/Flux, seed locked; reject any sheet whose stripes differ.
2 Storyboard: 8 shots, one still each, approved against the ref sheet before any video.
3 Image-to-video: one shot at a time from its storyboard still, fixed seed 7, 5 s, 24 fps, 1080p.
4 Lock-check each shot: LOCK string, stripes, palette, rain density, glow radius (see section 9); fail = regenerate.
5 Upscale + denoise: Topaz Video AI to 4K, light denoise only - never re-sharpen the fur.
6 Colour grade: DaVinci Resolve, teal-blue shadows, amber highlights, one LUT for all shots.
7 Edit + sound mix: assemble in story order, 5 s per shot, cross-dissolve 12 frames, lay the locked sound bed (section 7), final loudness -16 LUFS.

6. TOOLCHAIN & SETTINGS
Stills: Midjourney v6 / Flux.1 Pro - 16:9, stylize 250, seed 7.
Video: Kling 2.1 or Veo 3 image-to-video - seed 7, 24 fps, 1080p, CFG 7, motion 5, camera fixed unless the shot says move.
Upscale: Topaz Video AI - 4K, denoise light, no sharpening.
Grade: DaVinci Resolve - one LUT, shadows #2B4A6B, highlights #F5A623.
Edit: Premiere Pro / CapCut - 5 s shots, 12-frame dissolves.
Sound: Reaper / Audacity - rain -18 dB, hum 60 Hz, motif A minor, -16 LUFS.

7. SOUND DESIGN - ONE LOCKED BED, ALL SCENES
Rain loop at -18 dB under everything, same recording, never swapped; lantern hum, warm 60 Hz drone, fades in at S2, never leaves; music-box theme in A minor, same 8-note motif in every scene, sparse in S1, full by S5; voice: no dialogue, only soft mews, same kitten voice, recorded once and reused; thunder distant, low, never over the hum; final mix -16 LUFS, stereo, rain wide, motif centred.

8. VISUAL QUALITY - LIGHT, COLOUR, CAMERA
Light arc: cold blue only (S1) -> first amber (S2-S3) -> amber leads, blue recedes (S4-S6) -> all warm gold (S7-S8). One light logic: the lantern is the only warm source; everything warm in frame must trace to it.
Colour: locked palette - rain blue #2B4A6B, night indigo #1B2A44, lantern amber #F5A623, fur amber #E8893B, cream #FFF3D6. No other saturated colour.
Camera: 35mm is home; go wider (24-28mm) only to show the street waking, longer (50-85mm) only for Milo's face; one move per shot, slow; eye level or below - never look down on Milo except S5's crane.
Texture: soft 3D fur, visible stripes in every frame, wet cobble reflections in every outdoor shot, rain visible in S1-S6, gone by S8.

9. CONSISTENCY CHECKLIST - PASS/FAIL EVERY SHOT
[ ] Same LOCK string pasted verbatim? [ ] Stripes match the ref sheet? [ ] Head = 1/3 of body? [ ] Seed 7, 24 fps, 1080p? [ ] Palette only from section 8? [ ] Rain density right for the scene (heavy S1 -> none S8)? [ ] Lantern glow radius grows shot by shot? [ ] Sound bed unchanged (rain -18 dB, hum 60 Hz, same motif)? [ ] No second cat, no text, no warped paws? A shot failing any box is regenerated, never patched by loosening the lock.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    if not 1 <= len(ENTRY) <= 1000:
        print("entry.txt must be 1-1000 characters, got %d" % len(ENTRY),
              file=sys.stderr)
        return 1
    sys.stdout.write(FORMULA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
