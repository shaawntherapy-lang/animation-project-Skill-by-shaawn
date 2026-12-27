# Brief: 25-second vertical product film, built from scratch by you

You are the director and the graphics programmer. Product: EcoBe Hyaluronic Acid Boosting Ampoule (brand: Bevira Organics). Work only inside this folder.

## Files you get
- assets/product.jpg: 1000x1000 packshot on white. Glass bottle: body x 337..662, y 422..893 px (centre x 499.5); label/blue liquid zone y 460..838; clear glass above and below it; white cap y 268..422, half-width 97 px; white rubber bulb above it, half-width 48 px, top y 104.
- assets/logo.png (RGBA, 1055x1055), assets/serif.ttf, italic.ttf, jost.ttf (variable fonts; Turkish glyphs), assets/audio.wav (finished 25 s soundtrack).

## Output
1080x1920, 60 fps, exactly 1500 frames (25.000 s), one MP4 with the soundtrack.

## Story (on-screen text exactly as written, Turkish)
1. 0-5.9 s: cracked dry warm earth with bare trees. Text 0.1-1.8 s "Cildin susadı mı?". One big water drop falls and hits at 2.75 s: splash crown, water spreads, cracks close, trees turn green, colour goes from warm to pale blue.
2. 5.9-12.7 s: the drop sinks through 8 stacked transparent discs of water. It passes disc i (i=0..7) at 6.65+0.68*i s; each lights up and a big counter shows 1..8 with the word "katman". At the 8th also "Hiyalüronik Asit".
3. 12.7-18.3 s: split view at the waterline: the real bottle drops into water, impact at 13.55 s, splash, bubbles, light rays. Text 14.55-18.1 s "Derinlemesine nem."
4. 18.3-25 s: hero shot: bottle on a wet reflective floor, floating water spheres, green trees softly out of focus behind. Logo at 20.0 s, "EcoBe Hyaluronic Acid Boosting Ampoule" at 21.0 s, "Az karmaşa. Daha çok özen." at 21.6 s. Fade to pale blue 24.05-24.92 s.
The sound effects in audio.wav sit on exactly these times.

## Hard rules
- The bottle must look exactly like the photo: take the label from product.jpg as a texture; never redraw or retype it; keep its colours (the label is clearly light blue, not white).
- All 11 effects must be clearly visible somewhere: displacement mapping, fractal trees, alpha masking, procedural textures, soft shadows (PCSS or area light), ambient occlusion (GTAO or ray traced), planar reflection, flow map, particle system, volumetric lighting, emissive + bloom.
- Text never covers the bottle or gets lost; keep it inside x 90..990 and y 130..1600.
- No medical claims, no other text. Premium, clean Korean skincare look. Not a flat 2D look: real 3D with perspective, refraction and lighting.

## Machine
Linux, 4 CPU cores, NO GPU. clang++ 18 (C++20), Python 3 with numpy and Pillow, ffmpeg. No internet for the build. Headless Chromium has only software WebGL (slow). The finished film must render in under 40 minutes using all 4 cores (so about 6 s per frame per core at most). I would expect a CPU ray tracer / ray marcher in C++, but the approach is yours.

## Contract
- Write all source here. `build.sh` builds everything. `still.sh <second> <out.png> [scale]` renders one finished frame with text (scale 0.5 = half size). `render.sh` renders the film in resumable chunks with 4 workers and writes `film.mp4`.
- You cannot run shell commands in this session: I run them and send you compiler errors, timings and PNG frames. So write complete, careful code; no placeholders, no TODO.
