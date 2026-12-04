# CDS Reference Study 002

Batch 011–020; 345.5 seconds. Alphabetical filename order. Frame-sampled visual analysis, not exact keyframe recovery. 015 and 017 share the same advertisement.

## Reference observations

### CDS-REF-011 — Sol software narrative

Black opening; evolution montage 8–22s; email metaphor 35–43s; archive and notifications 43–57s; brand reveal 57–65s; product halo 65–83s; museum 91–96s.

Candidate techniques: Historical technology montage, Accumulating envelope sprites, Stacked phone notifications, Document highlight sweep, CRT scanlines, Iridescent UI halo, Luminous logo reconstruction, Virtual museum exhibition, Icon color interpolation, Minimal early-access end card.

### CDS-REF-012 — Barsol cinematic interview

0–3s oversized red text; 4s floating photos; 7–10s printer and workstation; 14s silhouette; 18–23s card and script inserts; 27–30s text behind subject; logo close.

Candidate techniques: Perspective background lettering, Subject-masked oversized headline, Stacked repeated words, Curved conversational caption, Radial presenter text, Script and sans pairing, Horizontal text motion blur, Architectural text integration, Headline extrusion, Floating media cards, Silhouette cutaway, Directional blur, Flash transition, Layered product cards.

### CDS-REF-013 — Named experimental effects

0–1s blob tracking; 1–2s datamoshing; 2–3s dither; 3–4s Fukibokashi; 4–5s ASCII; 5–6.6s chrome; 6.6–8.3s CRT; 8.3–9.4s Xerox; 9.4–11s drawn rotoscope.

Candidate techniques: Blob tracking, Datamoshing, 1-bit dithering, Fukibokashi gradient, ASCII art, Y2K chrome lettering, CRT emulation, Xerox art, Hand-drawn rotoscoping.

### CDS-REF-014 — Minimal creative identity

0–1.5s guides and greeting; 1.5–3.5s silhouette; 3.5–5.5s eye; 5.5–7.5s changing roles; 8–11s signature.

Candidate techniques: Animated alignment guides, Individual glyph positioning, Silhouette identity layout, Illustrated eye blink, Procedural iris texture, Pupil shape morph, Rotating role labels, Proofreading underline, Cursor interaction, Microtype signature.

### CDS-REF-015 — Higgsfield commercial

0–1.5s multistyle wordmark; 3.7–5.2s button; 5.2–7.4s loading; 7.4–10.4s prompt; 10.4–12.6s statuses; 12.6–16.3s output and metrics.

Candidate techniques: Multistyle glyph morph, Neon edge glow, Cursor button activation, Prompt typing, Loading status sequence, Social video preview card, Animated performance bars, Metric highlight.

### CDS-REF-016 — Noir embedded edit

0–5s signage; 5–15s red/white lettering; 15–29s environmental lettering; 29–36s closing; reaction footage afterward excluded.

Candidate techniques: Selective red isolation, Perspective tracked headline, Architectural surface text, Neon script sign, Condensed and handwritten pairing, Camera-linked text, Atmospheric grain, High contrast monochrome, Foreground text occlusion, Environmental bloom.

### CDS-REF-017 — Higgsfield timeline companion

Same advertisement as 015 with multitrack timeline underneath; labels too small to identify exact clips.

Candidate techniques: Multitrack event scheduling.

### CDS-REF-018 — Expressive kinetic type

0–3s overhead diagonal type; 5–7s silhouette poster; 7–11s curved text; 11–14s environmental headline; 14–17s deadline surfaces; 21–25s phone/type interaction; 25–32s CTA.

Candidate techniques: Diagonal typography wallpaper, Subject surrounded by words, Perspective tracked headline, Curved word deformation, Object-through-word interaction, Silhouette poster layout, Semantic word scaling, Environmental microannotations, Curved radial CTA, Multiplane typography.

### CDS-REF-019 — Conceptual brand motion

0–4s numeric montage; 4–8s dot field; 8–12s orb and brackets; 12–15s organic masks; 15–19s prompt; 19–24s circles and particles; 24–25s logo.

Candidate techniques: Numeric typography progression, Point-to-particle transformation, Distributed particle field, Animated bracket framing, Image inside typographic symbol, Organic image-mask morph, Voice orb simulation, Expanding prompt input, Circular media constellation, Generative colored dots, Shape-to-logo resolution.

### CDS-REF-020 — AI editing commercial

0–4s lit studio; 4–8s pixel type; 8–12s software diagram; 12–16s keyboard text; 16–20s timeline lettering; 20–28s irregular curves; 28–35s numeric anchor and CTA.

Candidate techniques: RGB-lit scene typography, Pixelated glyph reconstruction, Distressed headline offset, Software connection diagram, Keyboard perspective typography, Luminous timeline lettering, Cylindrical word deformation, Mixed-scale sentence layout, Floating media environment, Oversized numeric anchor, Tracked cinematic CTA.

## Technical recipes (proposed parameters, not recovered source settings)

### Environmental typography

Implementation: Track planar surface or camera; use homography/3D transform, subject alpha mask and matched lighting.

Starting parameters: 0.4–1.2s reveal; hold through spoken keyword; 2–8px blur only during rapid motion.

Acceptance: Mask edge must remain stable; no drift or unreadable text.

### Curved kinetic caption

Implementation: Place glyphs along arc by measured advance; tangent rotation; animate arc and emphasis independently.

Starting parameters: 0.25–0.6s entry; bend 10–35 degrees initially.

Acceptance: Read left to right; avoid excessive tilt and facial obstruction.

### Dither and ASCII

Implementation: Sample luminance in linear light; use Bayer 4x4 or glyph density lookup; render deterministic frames.

Starting parameters: Cell size 3–8px for dither; 8–16px for ASCII at 1080px width.

Acceptance: No unintended flicker; subject silhouette remains recognizable.

### Iridescent halo

Implementation: Blur layered radial gradients around masked interface; animate hue phase and radius.

Starting parameters: 0.8–2s; blur 40–100px at 1080p.

Acceptance: Do not reduce UI contrast or cover controls.

### Cursor choreography

Implementation: Interpolate cursor path with easing, align arrival to button state and optional click event.

Starting parameters: 0.25–0.65s travel; 2–4 frame compression.

Acceptance: Cursor must land on the correct target; no false product claims.

### Particle field

Implementation: Seed positions and colors; animate initial point into distributed targets.

Starting parameters: 0.8–2.5s; 20–100 particles.

Acceptance: Deterministic output, uncluttered focal point.

### Silhouette poster

Implementation: Segment foreground; use solid color canvas and condensed type; retain subject outline.

Starting parameters: 0.4–1.0s entry; high contrast.

Acceptance: No clipped key words or poor alpha edges.

### Audio event scheduler

Implementation: Create separate event tracks for speech, music, ambience, UI, impacts and transitions.

Starting parameters: Sync event onset to visual cue; set gain per event and duck music under speech.

Acceptance: Inspect rendered mix; do not infer source effects from timeline labels.

## Global creative rules

Select an art direction from footage, audience, narrative and brand. Use semantic text emphasis, stable foreground masks, controlled pacing, and contextually relevant media. Never infer view causation from aesthetic features. Use verified figures and licensed assets.

## Limitations

Frame sampling may miss transient effects; exact fonts, original easing, sound identities and production methods are unknown. No code implemented or rendered; no GitHub write performed. Combined index contains candidate records, not deduplicated unique effects.