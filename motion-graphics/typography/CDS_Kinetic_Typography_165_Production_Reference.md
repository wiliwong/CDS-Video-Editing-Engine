# CREATIVE DREAMS STUDIO
## Kinetic Typography & Caption Effects — Production Reference
**Edition:** 1.0 | **Scope:** K001–K165 | **Language:** English

### Purpose and authority
This is a reusable reference for the Creative Dreams Studio video-editing GPT Project. It consolidates the 165 previously demonstrated kinetic typography techniques, preserving their numbering and names. The implementation guidance expands the original web prototypes into production specifications; it does not imply that these effects have already been implemented, tested or installed as renderable presets. Technique names are internal descriptive labels, not necessarily standardized industry terms. Some entries deliberately overlap: choose the one whose mechanism best matches the shot.

### Mandatory operating instructions for the editing project
- Analyze the footage, spoken script, narrative, brand, audience and delivery platform before choosing typography. Select effects for meaning and readability, not for novelty alone.
- Use this reference on every edit as a selection library, not a requirement to add an effect to every shot. For each typographic beat, identify the effect ID, text, start/end frame, target region, style ID if relevant, layers, keyframes, easing, and audio cue.
- Distinguish a static type treatment (see the companion library) from a kinetic behavior. Combine a compatible typeface or custom lettering design with one primary motion mechanism and, when justified, a secondary accent.
- Create real editing layers. Use GPT Image for isolated assets, transparent objects, textures and artwork when appropriate; do not generate complete flattened slides in place of animation. Use authorized real photography or footage when available and appropriate. Identify AI-generated assets honestly.
- For a product halo, isolate the product, animate the text ring independently, render rear text below the object and front text above it. Use projection and depth-dependent scale/visibility; do not merely draw a flat ellipse on top.
- Captions must match the spoken words, use actual audio timestamps, and stay readable over the footage. Prioritize a stable readable hold over excessive movement. Keep text away from faces, products and platform interface regions.
- Use easing intentionally: ease-out for arrival, ease-in for exit, ease-in-out for continuous transitions, damped springs only where physical rebound makes sense. Timing suggestions are starting points, not universal rules. At 30 fps, 0.1 s = 3 frames. Scale pixel-based values proportionally with resolution.
- Sound design should support meaningful visual beats: subtle paper/ink sounds for drawing, metallic details for product reveals, and impacts for genuine emphasis. Do not add a sound to every glyph by default.
- Validate actual renders at delivery resolution and frame rate: read captions on a phone-sized preview, inspect masks and alpha edges, confirm audio sync, check contrast and avoid unsafe flashing. Confirm final MP4 playback; never claim an effect was rendered if only a prototype or plan exists.

### How to retrieve a technique
Search by ID (e.g., K062), name (Diagonal orbit), category, intended use or implementation terms. Each entry contains an actionable definition and a use/quality guardrail. When authoring an edit decision list, reference the ID and specify the exact shot parameters.

**Example edit decision (illustrative):** K062 Diagonal orbit + static S263 Diagonal typography halo, 2.0–5.5 s, isolated perfume bottle, rear ring → bottle → front ring, 28° tilt, slow clockwise rotation, restrained serif lettering, subtle metallic sweep. Values are creative starting points, not fixed requirements.

### Selection guide
- Luxury/product: K062–K063, K067–K069, K136–K145; restrained pace, real product imagery, elegant typography.
- Educational/Vox: K013–K016, K106–K115, K116–K125; explain with diagrams, evidence and purposeful annotations.
- Viral/talking head: K004, K049–K054, K076–K085, K146–K155; speech-synchronized emphasis and selective pattern interrupts.
- Mixed media: K044–K048, K126–K135, K156–K165; separate cutouts, masks, meaningful transitions.


### Category index

| IDs | Category | Entries |
|---|---|---:|
| K001–K006 | Entrances, masks and reveals | 6 |
| K007–K012 | Distortion, elasticity and physical movement | 6 |
| K013–K018 | Drawing and editorial typography | 6 |
| K019–K024 | Transformations and depth | 6 |
| K025–K030 | Experimental and viral typography | 6 |
| K031–K036 | Editorial and cinematic typography | 6 |
| K037–K042 | Experimental distortion | 6 |
| K043–K048 | Drawing, ink and handcrafted typography | 6 |
| K049–K054 | Viral typography and impact | 6 |
| K055–K060 | Spatial compositions and transitions | 6 |
| K061–K065 | Orbital typography foundations | 5 |
| K066–K075 | Orbital and spatial typography | 10 |
| K076–K085 | Caption choreography | 10 |
| K086–K095 | Masks and reveals | 10 |
| K096–K105 | Physical and elastic typography | 10 |
| K106–K115 | Editorial and Vox typography | 10 |
| K116–K125 | Drawing and ink | 10 |
| K126–K135 | Mixed media and layers | 10 |
| K136–K145 | Commercial and luxury typography | 10 |
| K146–K155 | High-energy and viral typography | 10 |
| K156–K165 | Transitions and morphs | 10 |

---

## Category 01 — Entrances, masks and reveals (K001–K006)

**Production standard:** Use opacity, position, clipping and stagger as separate channels. Start with a 0.25–0.6 s reveal; hold until the phrase has been read. Use measured glyph bounds and a fixed matte.

### K001 — Character stagger

**Definition and implementation:** Reveal individual glyphs with successive time offsets; animate baseline Y, opacity and a slight rotation, with 25–70 ms between characters and a 180–350 ms eased settle.

**Best application:** Hooks, rhythmic emphasis.

**Quality guardrail:** Keep words readable and preserve kerning.

### K002 — Masked reveal

**Definition and implementation:** Move the text from below its baseline through a stationary rectangular matte; keep the matte in composition coordinates, not attached to the moving glyphs.

**Best application:** Elegant titles.

**Quality guardrail:** Allow descenders and overshoots inside the matte.

### K003 — Horizontal wipe

**Definition and implementation:** Keep the word stationary and animate a left-to-right alpha matte across its width, optionally leading with a narrow accent edge.

**Best application:** Product names and documentary labels.

**Quality guardrail:** Do not slide the text when a wipe is intended.

### K004 — Word-by-word drop

**Definition and implementation:** Place words at their final measured positions, then drop each from above with a 60–150 ms offset and a brief deceleration.

**Best application:** Spoken phrases.

**Quality guardrail:** Align arrivals to speech rather than arbitrary rhythm.

### K005 — Blur to focus

**Definition and implementation:** Animate Gaussian blur from roughly 12–20 px at 1080p to zero while opacity rises and tracking contracts gently.

**Best application:** Cinematic titles.

**Quality guardrail:** Hold the fully sharp state, not a permanently blurred caption.

### K006 — Shutter reveal

**Definition and implementation:** Open two opposing horizontal masks from the centerline while a slightly stretched title returns to its normal proportions.

**Best application:** Compact impact transitions.

**Quality guardrail:** Avoid clipping ascenders or descenders at the end.

## Category 02 — Distortion, elasticity and physical movement (K007–K012)

**Production standard:** Use a neutral resting pose and a physically motivated anchor. Start with a 0.35–0.8 s accent, damp quickly, and do not deform essential subtitles for their whole display time.

### K007 — Stretch typography

**Definition and implementation:** Animate horizontal and vertical glyph scale inversely, anchoring at the optical center; return to native proportions after the accent.

**Best application:** Expressive hooks.

**Quality guardrail:** Do not confuse deformation with a genuine variable-width font.

### K008 — Gravity & squash

**Definition and implementation:** Drop a word toward a baseline, compress its height and widen it on contact, then rebound with decreasing amplitude.

**Best application:** Weight, impact and humor.

**Quality guardrail:** Anchor squash to the contact point.

### K009 — Wave typography

**Definition and implementation:** Offset individual glyphs in Y with a phase-shifted sinusoid and optional tangent rotation, maintaining their horizontal advance.

**Best application:** Fluidity, sound and fashion.

**Quality guardrail:** Restrain amplitude for readable captions.

### K010 — Elastic overshoot

**Definition and implementation:** Scale or translate a title past its target, reverse briefly and damp toward the resting transform.

**Best application:** Energetic reveals.

**Quality guardrail:** One or two small overshoots are usually enough.

### K011 — Velocity & motion blur

**Definition and implementation:** Translate type rapidly through the frame, sample motion along its actual direction, decelerate into a crisp hold.

**Best application:** Sport and automotive.

**Quality guardrail:** Use blur only during movement and avoid leaving ghosts on the hold.

### K012 — Compression

**Definition and implementation:** Reduce width or tracking toward a fixed center, building tension before returning to regular spacing.

**Best application:** Pressure and constraint.

**Quality guardrail:** Prevent overlapping strokes and illegible words.

## Category 03 — Drawing and editorial typography (K013–K018)

**Production standard:** Use separate ink paths, text and highlight layers. Draw strokes in 0.3–0.7 s, following the semantic accent; preserve natural imperfections without obstructing the text.

### K013 — Hand-drawn highlight

**Definition and implementation:** Reveal a slightly irregular marker stroke behind an existing word using a progressive path or textured alpha matte.

**Best application:** Vox-style emphasis.

**Quality guardrail:** Choose contrasting ink and keep glyphs above the highlight.

### K014 — Drawn underline

**Definition and implementation:** Animate stroke length along a custom irregular Bézier line below the keyword, optionally adding a second shorter stroke.

**Best application:** Editorial emphasis.

**Quality guardrail:** Avoid descenders and use genuine path-length animation.

### K015 — Cross-out & replace

**Definition and implementation:** Draw a strike across an old word, then reveal a contrasting replacement beside or below it, with clear temporal separation.

**Best application:** Myth versus fact and humor.

**Quality guardrail:** Ensure the initial word remains understandable.

### K016 — Hand-drawn circle

**Definition and implementation:** Trace an imperfect closed or nearly closed loop around the target with varying stroke width and an intentional overlap.

**Best application:** Evidence and feature callouts.

**Quality guardrail:** Leave breathing room around text.

### K017 — Ink stamp impact

**Definition and implementation:** Bring a stamp down from an enlarged state, settle with a small rotation and apply a distressed ink texture clipped to the lettering.

**Best application:** Labels and verdicts.

**Quality guardrail:** Avoid distress that destroys small characters.

### K018 — Mixed typography

**Definition and implementation:** Compose a phrase with contrasting type families, e.g. condensed sans and italic serif; animate each semantic segment on its own beat.

**Best application:** Premium editorial titles.

**Quality guardrail:** Limit the number of families and balance optical sizes.

## Category 04 — Transformations and depth (K019–K024)

**Production standard:** Use camera projection or explicit layer ordering. Maintain consistent geometry through the transformation and hold a readable front-facing state.

### K019 — Outline to fill

**Definition and implementation:** Keep a consistent glyph outline while a solid interior fades or wipes in through the same glyph mask.

**Best application:** Brand titles and transitions.

**Quality guardrail:** Do not double the apparent stroke weight at completion.

### K020 — Rolling words

**Definition and implementation:** Move a vertical stack of replacement words through a fixed-height matte; ease each change and hold on aligned baselines.

**Best application:** Lists and alternative concepts.

**Quality guardrail:** Reserve enough width for the longest word.

### K021 — 3D extruded type

**Definition and implementation:** Create depth by extruding glyph geometry or stacking offset silhouettes; rotate a camera or text object with consistent lighting.

**Best application:** Hero titles.

**Quality guardrail:** Use true 3D when available and label offset layers as simulated depth.

### K022 — 3D flip reveal

**Definition and implementation:** Rotate text around a horizontal or vertical axis with perspective projection, hide the reverse face and settle front-on.

**Best application:** Scene changes.

**Quality guardrail:** Avoid mirrored text and allow a readable resting phase.

### K023 — Font weight transition

**Definition and implementation:** Interpolate the weight axis of an actual variable font, preserving baseline and compensating for width changes if necessary.

**Best application:** Keyword emphasis.

**Quality guardrail:** If unsupported, crossfade discrete weights rather than claim true interpolation.

### K024 — Text on a path

**Definition and implementation:** Position glyphs along arc length of a curve and rotate them to its tangent; animate the start offset continuously.

**Best application:** Circular branding, labels and orbit foundations.

**Quality guardrail:** Avoid uneven letter spacing on tight curves.

## Category 05 — Experimental and viral typography (K025–K030)

**Production standard:** Use brief accents of 0.15–0.5 s, and only where they support meaning. Preserve a clear before/after state and avoid distracting repeated flashes.

### K025 — Character explosion

**Definition and implementation:** Separate glyph layers from their original layout, assign outward velocity, rotation and fading; reverse or cut after dispersion.

**Best application:** Impact or breakdown metaphors.

**Quality guardrail:** Show the complete word before it fragments.

### K026 — RGB glitch

**Definition and implementation:** Duplicate the text into color channels, displace short horizontal slices for brief bursts, then restore exact alignment.

**Best application:** Digital failure and pattern interrupts.

**Quality guardrail:** Avoid rapid high-contrast flashes.

### K027 — Typographic slice

**Definition and implementation:** Divide the word into complementary masks and move the segments in opposing directions, keeping a shared source layout.

**Best application:** Fashion and sharp transitions.

**Quality guardrail:** Align the halves precisely when closed.

### K028 — Echo typography

**Definition and implementation:** Repeat the same word as offset outlines or translucent copies that trail the primary word and fade.

**Best application:** Music and sports.

**Quality guardrail:** Preserve a clearly dominant foreground instance.

### K029 — Typewriter effect

**Definition and implementation:** Reveal characters in logical order at a controlled cadence, optionally with a blinking cursor and typing sounds.

**Best application:** Documents and investigative sequences.

**Quality guardrail:** Account for punctuation and reading speed.

### K030 — Object occlusion & depth

**Definition and implementation:** Place moving text behind an isolated foreground object using its alpha matte, with additional front text if needed.

**Best application:** Product or person integration.

**Quality guardrail:** Preserve accurate edges and consistent depth order.

## Category 06 — Editorial and cinematic typography (K031–K036)

**Production standard:** Use deliberate optical alignment, slow easing and restrained typography. Allow 0.5–1.2 s for refined entrances; prioritize a stable, legible composition.

### K031 — Cinematic tracking

**Definition and implementation:** Animate letter spacing from wide to a refined resting value, with slow opacity easing and stable optical center.

**Best application:** Prestige titles.

**Quality guardrail:** Avoid extreme spacing in small text.

### K032 — Cinematic title build

**Definition and implementation:** Reveal a small spaced eyebrow first, then a larger serif or sans title with a separate delayed motion.

**Best application:** Film-inspired hierarchy.

**Quality guardrail:** Align both lines and keep secondary text subordinate.

### K033 — Chapter number reveal

**Definition and implementation:** Slide a large chapter numeral into position while a separate clipped chapter title follows.

**Best application:** Documentaries and sections.

**Quality guardrail:** Keep numbering consistent and meaningful.

### K034 — Modular typographic grid

**Definition and implementation:** Arrange glyphs or word units in fixed cells, then reveal them in a planned sequence via opacity or scale.

**Best application:** Graphic posters.

**Quality guardrail:** Maintain grid alignment and readable order.

### K035 — Rotating baseline

**Definition and implementation:** Rotate a whole title or its baseline from a deliberate angle toward horizontal; optionally use a camera roll.

**Best application:** Editorial transitions.

**Quality guardrail:** Avoid rotating the entire frame unnecessarily.

### K036 — Luxury line reveal

**Definition and implementation:** Draw a thin rule between a brand name and small descriptor; reveal the secondary line after the rule begins.

**Best application:** Fragrance and jewelry.

**Quality guardrail:** Maintain generous spacing and subtle motion.

## Category 07 — Experimental distortion (K037–K042)

**Production standard:** Use continuous vector/mesh deformation when possible. Match the original letter skeleton at the end and avoid uncontrolled overlapping glyphs.

### K037 — Rubber letters

**Definition and implementation:** Stretch and squash each glyph with a phase offset and baseline anchoring, mimicking soft elastic material.

**Best application:** Playful motion.

**Quality guardrail:** Avoid excessive distortion during reading.

### K038 — Curved baseline warp

**Definition and implementation:** Bend a word onto an animated arc, adjusting glyph position and tangent rotation while preserving measured advance.

**Best application:** Organic titles.

**Quality guardrail:** Use a continuous mesh warp for true bending of strokes.

### K039 — Liquid distortion

**Definition and implementation:** Displace glyph pixels or vector mesh with evolving smooth noise and directional flow, resolving into crisp type.

**Best application:** Fluid products and transitions.

**Quality guardrail:** Avoid merely scaling the text and calling it liquid.

### K040 — Accordion fold

**Definition and implementation:** Split the word into narrow panels, rotate panels about alternating hinges in perspective, then flatten.

**Best application:** Dimensional transitions.

**Quality guardrail:** Conceal back faces or intentionally texture them.

### K041 — Traveling bulge

**Definition and implementation:** Move a localized scale or mesh displacement pulse across the letters from one end to the other.

**Best application:** Beat accents and emphasis.

**Quality guardrail:** Keep adjacent glyphs from colliding.

### K042 — Infinite type tunnel

**Definition and implementation:** Create nested copies of a word in perspective, advancing their depth and recycling distant copies seamlessly.

**Best application:** Immersive transitions.

**Quality guardrail:** Fade distant layers and control visual density.

## Category 08 — Drawing, ink and handcrafted typography (K043–K048)

**Production standard:** Use genuine textured mattes, individually drawn paths and paper layers. Animate the reveal edge rather than moving a finished flattened design.

### K043 — Organic ink reveal

**Definition and implementation:** Grow an irregular ink matte with branching edges and textured diffusion to uncover stationary lettering.

**Best application:** Cinematic craft and luxury.

**Quality guardrail:** Retain clean legibility after the ink settles.

### K044 — Magazine cutout letters

**Definition and implementation:** Place individually styled glyphs on independently cut paper shapes, then assemble with slight rotation and shadow.

**Best application:** Collage and playful editorial.

**Quality guardrail:** Ensure the reading order remains clear.

### K045 — Handwriting write-on

**Definition and implementation:** Animate the actual centerline paths of handwritten letters in correct stroke order using trim paths.

**Best application:** Signatures and notes.

**Quality guardrail:** Do not use an outline reveal that writes both sides simultaneously.

### K046 — Boiling hand-drawn type

**Definition and implementation:** Cycle subtly different drawn contours at roughly 6–12 updates per second while preserving a stable glyph silhouette.

**Best application:** Handmade animation.

**Quality guardrail:** Small variations are preferable to jittering entire words.

### K047 — Torn paper text reveal

**Definition and implementation:** Move a rough-edged paper layer or tear matte away from the hidden lettering, with a matching edge shadow.

**Best application:** Mixed media and evidence.

**Quality guardrail:** Tear direction and paper texture must remain coherent.

### K048 — Classified redaction

**Definition and implementation:** Cover words with opaque bars, then retract or remove them sequentially to reveal the selected information.

**Best application:** Investigative storytelling.

**Quality guardrail:** Use genuine solid redactions for concealment.

## Category 09 — Viral typography and impact (K049–K054)

**Production standard:** Use word-level audio timestamps; impacts should be brief and captions should remain readable for the actual spoken phrase. Avoid treating every word as a hook.

### K049 — Camera slam

**Definition and implementation:** Scale a title rapidly toward camera, slightly overshoot, settle and add a short synchronized impact.

**Best application:** Opening hooks.

**Quality guardrail:** Leave enough time to read after the slam.

### K050 — Progressive karaoke fill

**Definition and implementation:** Reveal a contrasting color over caption glyphs in proportion to word or syllable timestamps while retaining the base text.

**Best application:** Speech captions.

**Quality guardrail:** Align to actual audio rather than a uniform animation duration.

### K051 — Word emphasis switch

**Definition and implementation:** Move typographic emphasis between words by changing their color, weight or backing plate at speech-aligned times.

**Best application:** Talking heads.

**Quality guardrail:** Only one dominant word at a time unless meaning requires otherwise.

### K052 — Odometer counter

**Definition and implementation:** Roll individual digit columns through clipped windows with carry behavior and accurate start/end values.

**Best application:** Metrics and counters.

**Quality guardrail:** Use real figures or label examples as illustrative.

### K053 — Alert typography

**Definition and implementation:** Reveal a high-contrast warning label with a controlled scale or color accent and stable hold.

**Best application:** Urgency.

**Quality guardrail:** Avoid repeated flashing and reserve for meaningful warnings.

### K054 — Selective word punch

**Definition and implementation:** Briefly scale only the key spoken word while neighboring words remain stable or reflow deliberately.

**Best application:** Dynamic captions.

**Quality guardrail:** Do not obscure adjoining words or faces.

## Category 10 — Spatial compositions and transitions (K055–K060)

**Production standard:** Create separate planes, masks and material layers. Keep camera movement and light direction consistent and allow clear reading at the transition endpoints.

### K055 — Rotating 3D type cube

**Definition and implementation:** Map words to different faces of a rotating cuboid; rotate between readable faces with correct perspective and hidden backs.

**Best application:** Short phrase sequences.

**Quality guardrail:** Hold faces front-on long enough to read.

### K056 — Animated light sweep

**Definition and implementation:** Move a narrow specular gradient through a glyph alpha mask over a stable base fill.

**Best application:** Premium products.

**Quality guardrail:** Keep the base readable without the highlight.

### K057 — Animated reflection

**Definition and implementation:** Mirror the title below a virtual reflective plane, fade by distance and animate slight blur or ripple distortion.

**Best application:** Glass and luxury.

**Quality guardrail:** Align the reflection to the same contact plane.

### K058 — Dual direction type ticker

**Definition and implementation:** Move two continuous text bands in opposite directions, repeating enough content to avoid visible gaps.

**Best application:** Sports and music.

**Quality guardrail:** Distinguish decorative repetition from essential captions.

### K059 — Moving texture inside type

**Definition and implementation:** Use a text alpha matte to reveal moving photography, texture or video inside letterforms while the outer silhouette remains fixed.

**Best application:** Visual metaphors.

**Quality guardrail:** Ensure contrast and avoid overly busy textures.

### K060 — Typographic camera portal

**Definition and implementation:** Push the camera through a large letter or opening in the word, using that silhouette as a transition matte to the next scene.

**Best application:** Immersive transitions.

**Quality guardrail:** Match the incoming shot to the opening and avoid accidental black gaps.

## Category 11 — Orbital typography foundations (K061–K065)

**Production standard:** Build rear-ring, isolated object and front-ring passes. Use a circular path projected into an ellipse, actual arc-length spacing, tangent orientation and depth sorting. Start with a slow 4–8 s revolution for luxury; accelerate only when the story calls for it.

### K061 — Classic 3D text halo

**Definition and implementation:** Arrange letters on a horizontal ellipse representing a projected circular ring; animate angular phase and render far letters behind the object, near letters in front.

**Best application:** Product showcases.

**Quality guardrail:** Maintain plausible perspective and evenly spaced arc-length positions.

### K062 — Diagonal orbit

**Definition and implementation:** Tilt a text ring in screen space and in depth around the object; animate phase while preserving its plane.

**Best application:** Luxury products.

**Quality guardrail:** Prevent the ring from cutting through the subject unnaturally.

### K063 — Dual counter-rotating halos

**Definition and implementation:** Create two separately tilted text rings with opposing angular velocities and per-glyph depth sorting.

**Best application:** Science and technology.

**Quality guardrail:** Differentiate rings by radius, weight or color without clutter.

### K064 — Vertical satellite typography

**Definition and implementation:** Orient the orbital plane vertically so text passes above and below the object, with front/back masking.

**Best application:** Creative reveals.

**Quality guardrail:** Fit the full vertical extent inside safe margins.

### K065 — Expanding typographic halo

**Definition and implementation:** Animate orbit radius outward and inward while maintaining a continuous phase and recalculating glyph positions.

**Best application:** Product reveals.

**Quality guardrail:** Adapt font scale or spacing so characters do not collide at small radii.

## Category 12 — Orbital and spatial typography (K066–K075)

**Production standard:** Use projected 3D coordinates per glyph, independent ring phases and alpha masks for the subject. Render distant glyphs before the subject and near glyphs afterward; test at full rotation. For a ring-to-title transition match each glyph to its measured final position.

### K066 — Planetary text halo

**Definition and implementation:** Rotate text around an object in a stable orbital plane, with far-side dimming and depth-correct occlusion.

**Best application:** Hero shots.

**Quality guardrail:** Distinct from a flat circular logo by foreground/background layering.

### K067 — Saturn typography

**Definition and implementation:** Use a wide, shallow elliptical ring around a central product, tilted like Saturn's rings and rendered in separate rear and front passes.

**Best application:** Luxury and technology.

**Quality guardrail:** Use consistent ring plane and avoid intersecting the product volume.

### K068 — Triple-axis orbit

**Definition and implementation:** Rotate three independent text rings on distinct 3D planes, with perspective projection and per-glyph depth ordering.

**Best application:** Technical hero shots.

**Quality guardrail:** Stagger speed and scale to keep the visual hierarchy.

### K069 — Spiral ascent

**Definition and implementation:** Move letters upward around a vertical helix, advancing angular phase and height together.

**Best application:** Product reveals.

**Quality guardrail:** Control pitch and camera framing so the spiral remains visible.

### K070 — Orbital convergence

**Definition and implementation:** Shrink or reorganize an orbital text layout into a central title by interpolating individual glyph positions and rotations.

**Best application:** Brand transitions.

**Quality guardrail:** Map glyph identities correctly and finish with normal kerning.

### K071 — Elliptical flyby

**Definition and implementation:** Move words around an ellipse with pronounced near/far scale, blur and depth differences as they approach camera.

**Best application:** Dynamic product sequences.

**Quality guardrail:** Avoid extreme perspective that makes the closest words unreadable.

### K072 — Text dome

**Definition and implementation:** Distribute glyphs across latitudinal rings on a hemispherical surface, projecting and shading according to curvature.

**Best application:** Science and sculptural typography.

**Quality guardrail:** Hide back-facing characters where appropriate.

### K073 — Gyroscopic typography

**Definition and implementation:** Rotate intersecting orbital rings while also changing their plane orientations over time.

**Best application:** Complex technology graphics.

**Quality guardrail:** Calculate consistent occlusion rather than simply stacking transparent circles.

### K074 — Helix typography

**Definition and implementation:** Map two strands of text to helices around a common axis, offset their phases and animate upward travel or rotation.

**Best application:** DNA-like and technical motifs.

**Quality guardrail:** Avoid implying a scientific structure unless accurate.

### K075 — Orbit to headline

**Definition and implementation:** Unwrap letters from a ring onto a straight baseline using matched glyph positions and tangent-to-upright rotation.

**Best application:** Smooth scene transitions.

**Quality guardrail:** Distinguish from a simple cut to a headline.

## Category 13 — Caption choreography (K076–K085)

**Production standard:** Use accurate word-level timestamps and measure text width dynamically. Keep captions within platform-safe regions, normally one or two short lines, with a consistent anchor. Never change spoken meaning to fit an effect.

### K076 — Active word capsule

**Definition and implementation:** Move a rounded backing shape to the measured bounds of the currently spoken word, updating width and position with timestamped easing.

**Best application:** Social captions.

**Quality guardrail:** Ensure contrast and avoid lag behind speech.

### K077 — Caption staircase

**Definition and implementation:** Place successive words at deliberately stepped baselines and reveal in speech order.

**Best application:** Energetic short-form.

**Quality guardrail:** Preserve reading direction and safe margins.

### K078 — Responsive caption layout

**Definition and implementation:** Recalculate layout when a keyword expands, smoothly moving neighboring words to new positions without collisions.

**Best application:** Expressive talking-head captions.

**Quality guardrail:** Use measured word bounds, not fixed spacing.

### K079 — Keyword takeover

**Definition and implementation:** Temporarily replace or subordinate the caption phrase with one large semantic keyword, then return to the sentence.

**Best application:** Hooks and payoffs.

**Quality guardrail:** Preserve full caption information elsewhere if needed.

### K080 — Caption conveyor

**Definition and implementation:** Translate sequential words through a stable reading window with clipped entrances and exits.

**Best application:** Rapid speech.

**Quality guardrail:** Avoid moving text too quickly to read.

### K081 — Alternating caption weights

**Definition and implementation:** Switch between light and heavy type on successive meaningful words using weight interpolation or discrete styles.

**Best application:** Rhythmic speech.

**Quality guardrail:** Reserve heavy weight for real emphasis.

### K082 — Caption domino

**Definition and implementation:** Rotate successive words around lower corners as though one tips the next into place.

**Best application:** Playful transitions.

**Quality guardrail:** Return every word to readable orientation.

### K083 — Sentence reconstruction

**Definition and implementation:** Break a phrase into logical fragments, then assemble them in reading order with matched endpoints.

**Best application:** Explanatory reveals.

**Quality guardrail:** Do not scramble words so long that meaning is lost.

### K084 — Caption spotlight

**Definition and implementation:** Sweep a localized brightness or color mask across words, synchronized with speech.

**Best application:** Guided reading.

**Quality guardrail:** Retain sufficient base contrast outside the spotlight.

### K085 — Floating speech fragments

**Definition and implementation:** Move independently positioned phrase fragments toward a coherent caption block with gentle depth and easing.

**Best application:** Conceptual narration.

**Quality guardrail:** Avoid prolonged drifting while speech continues.

## Category 14 — Masks and reveals (K086–K095)

**Production standard:** Keep the text and reveal matte independently addressable. Verify that masks fully expose all glyphs including ascenders and descenders; use alpha rather than a painted background when compositing over footage.

### K086 — Iris text reveal

**Definition and implementation:** Expand a circular alpha matte over a stationary word from a meaningful origin point.

**Best application:** Soft or optical reveals.

**Quality guardrail:** Expand enough to expose every glyph.

### K087 — Diagonal blade reveal

**Definition and implementation:** Sweep a straight diagonal matte across text, optionally pairing it with a moving edge accent.

**Best application:** Sharp commercial transitions.

**Quality guardrail:** Maintain the angle consistently.

### K088 — Venetian blind type

**Definition and implementation:** Divide text into parallel strips, reveal each through its own expanding mask or offset translation.

**Best application:** Stylized titles.

**Quality guardrail:** Avoid excessive strips at low resolution.

### K089 — Radial sector reveal

**Definition and implementation:** Rotate a wedge-shaped matte around a pivot to progressively uncover lettering.

**Best application:** Clock and circular motifs.

**Quality guardrail:** Ensure the wedge covers the entire glyph region.

### K090 — Scanning beam reveal

**Definition and implementation:** Move a narrow luminous scanning line over type, leaving revealed lettering behind.

**Best application:** Technical interfaces.

**Quality guardrail:** Distinguish the beam from the permanent text layer.

### K091 — Brush bristle reveal

**Definition and implementation:** Animate a textured stroke matte with uneven bristle edges across a title.

**Best application:** Ink and painted graphics.

**Quality guardrail:** Use real alpha texture for convincing edges.

### K092 — Double curtain reveal

**Definition and implementation:** Open two complementary mattes from the center outward or toward the center.

**Best application:** Balanced reveals.

**Quality guardrail:** Match the center split exactly.

### K093 — Checkerboard assembly

**Definition and implementation:** Reveal tiles of the glyph area in an ordered or seeded pattern until the full word appears.

**Best application:** Modular design.

**Quality guardrail:** Use small enough tiles without losing clarity.

### K094 — Slit scan typography

**Definition and implementation:** Slice a title into narrow bands and offset each band's movement in time, then align all slices.

**Best application:** Digital or wave transitions.

**Quality guardrail:** Align the final image pixel-perfectly.

### K095 — Negative space reveal

**Definition and implementation:** Use a moving contrasting shape to invert or uncover text only where the shape overlaps its glyph mask.

**Best application:** Minimal graphic transitions.

**Quality guardrail:** Maintain contrast inside and outside the shape.

## Category 15 — Physical and elastic typography (K096–K105)

**Production standard:** Animate actual transforms, velocities and damping or use an explicit physics-inspired easing model. Use fixed seeds for randomness and keep the settled state stable.

### K096 — Magnetic attraction

**Definition and implementation:** Animate scattered glyphs toward their measured final positions with acceleration and damped settling.

**Best application:** Assembly metaphors.

**Quality guardrail:** Use deterministic paths and avoid collisions at rest.

### K097 — Pendulum letters

**Definition and implementation:** Swing each glyph about a defined pivot with sinusoidal or damped angular motion, varying phase by character.

**Best application:** Playful suspended lettering.

**Quality guardrail:** Keep the pivot stable.

### K098 — Letter collision

**Definition and implementation:** Move two text fragments toward a contact point and simulate rebound or deformation before aligning.

**Best application:** Impact transitions.

**Quality guardrail:** Show believable contact timing rather than overlap.

### K099 — Spring suspension

**Definition and implementation:** Simulate glyph motion with damped spring equations or equivalent easing around a stable anchor.

**Best application:** Elastic labels.

**Quality guardrail:** Tune damping to avoid endless oscillation.

### K100 — Wind-blown typography

**Definition and implementation:** Apply directional force with staggered rotation and displacement to individual glyphs, optionally add directional blur.

**Best application:** Weather and speed.

**Quality guardrail:** Preserve coherent flow direction.

### K101 — Centrifugal lettering

**Definition and implementation:** Increase radial offsets as angular speed rises, then retract as motion slows.

**Best application:** Spinning transitions.

**Quality guardrail:** Maintain a consistent rotational center.

### K102 — Tension release

**Definition and implementation:** Stretch a word or expand tracking, then snap back with a brief overshoot on the accent.

**Best application:** Pressure and release.

**Quality guardrail:** Keep the starting and resting states readable.

### K103 — Weighted letter fall

**Definition and implementation:** Give glyphs different drop delays or damping characteristics while they share a baseline collision plane.

**Best application:** Expressive gravity.

**Quality guardrail:** Avoid suggesting mass alone changes gravitational acceleration.

### K104 — Shockwave deformation

**Definition and implementation:** Propagate a localized distortion pulse across a word from an impact origin, with amplitude decaying over distance.

**Best application:** High-energy emphasis.

**Quality guardrail:** Preserve final geometry.

### K105 — Floating buoyancy

**Definition and implementation:** Offset glyphs with slow phase-shifted vertical oscillations and gentle rotational drift.

**Best application:** Dreamlike titles.

**Quality guardrail:** Keep amplitude low for captions.

## Category 16 — Editorial and Vox typography (K106–K115)

**Production standard:** Use clear headline/metadata hierarchy and cite actual sources. Keep diagrams and annotations meaningful, and use authentic documents when claiming evidence.

### K106 — Footnote expansion

**Definition and implementation:** Animate a small numbered reference or note into a larger readable explanatory title using scale and layout changes.

**Best application:** Educational detail.

**Quality guardrail:** Preserve the reference relationship and citation accuracy.

### K107 — Definition typography

**Definition and implementation:** Reveal a headword, part of speech if relevant and a concise definition with distinct typographic hierarchy.

**Best application:** Explainers.

**Quality guardrail:** Use correct definitions and avoid excessive small text.

### K108 — Source citation build

**Definition and implementation:** Assemble a source label, publication or date under a headline using subtle stagger and line reveal.

**Best application:** Evidence graphics.

**Quality guardrail:** Use verified source information, not invented citations.

### K109 — Margin annotation

**Definition and implementation:** Draw a connector from a keyword to a handwritten or editorial note positioned in a margin.

**Best application:** Vox-style explanations.

**Quality guardrail:** Prevent connectors crossing unrelated text.

### K110 — Data-to-word transition

**Definition and implementation:** Transform an accurate number into a semantic label through a matched transition or masked replacement.

**Best application:** Data storytelling.

**Quality guardrail:** Retain the value long enough to read and avoid misleading equivalence.

### K111 — Editorial ruler

**Definition and implementation:** Animate a measurement line, tick marks and cursor to organize or quantify a title.

**Best application:** Technical explainers.

**Quality guardrail:** Label conceptual scales as such if not actual measurements.

### K112 — Newspaper column build

**Definition and implementation:** Reveal multiple aligned text columns with staggered line or block masks beneath a headline.

**Best application:** Editorial context.

**Quality guardrail:** Avoid placeholder text presented as real reporting.

### K113 — Timeline typography

**Definition and implementation:** Place labels and dates on a line, then reveal chronologically with a traveling marker.

**Best application:** Historical storytelling.

**Quality guardrail:** Maintain correct sequence and proportional spacing when representing time quantitatively.

### K114 — Evidence tag

**Definition and implementation:** Attach a small reference tag to a headline or asset via a quick reveal, stamp or connector.

**Best application:** Documentary evidence.

**Quality guardrail:** Do not imply unverified material is evidence.

### K115 — Focus bracket typography

**Definition and implementation:** Animate corner brackets toward a word's measured bounding box and hold as an emphasis cue.

**Best application:** Technical and documentary focus.

**Quality guardrail:** Leave padding and avoid obscuring glyphs.

## Category 17 — Drawing and ink (K116–K125)

**Production standard:** Build strokes as vector paths or transparent textured assets. Use variable pressure, slight irregularity and real stroke order when relevant; synchronize drawing sounds subtly.

### K116 — Ink trail lettering

**Definition and implementation:** Attach a progressive ink path to the moving word's trajectory or draw a custom underline after its motion.

**Best application:** Organic transitions.

**Quality guardrail:** Separate the trail from the text so it can decay independently.

### K117 — Pencil construction

**Definition and implementation:** Reveal baseline guides, bounding boxes and sketch strokes before resolving a clean title.

**Best application:** Design-process visuals.

**Quality guardrail:** Use a logical construction sequence.

### K118 — Chalk dust reveal

**Definition and implementation:** Use a granular glyph matte and small dust particles to uncover chalk-like lettering.

**Best application:** Handmade educational graphics.

**Quality guardrail:** Particles should originate near the writing or reveal edge.

### K119 — Marker loop emphasis

**Definition and implementation:** Trace an imperfect marker loop around a word, optionally add a second pass with slight offset.

**Best application:** Annotation and emphasis.

**Quality guardrail:** Avoid permanent busy looping during narration.

### K120 — Hand-drawn hatching

**Definition and implementation:** Build short parallel or crosshatched strokes behind or within a title to create shaded areas.

**Best application:** Illustrated editorial style.

**Quality guardrail:** Vary stroke pressure subtly and avoid reducing contrast.

### K121 — Scribble erasure

**Definition and implementation:** Use animated scribbles as a concealment matte or overlay to remove a word, then optionally replace it.

**Best application:** Corrections and playful transitions.

**Quality guardrail:** Distinguish erasure from a decorative scribble.

### K122 — Calligraphic flourish

**Definition and implementation:** Extend a custom tapered Bézier stroke from a serif or script letter with progressive drawing.

**Best application:** Luxury identity.

**Quality guardrail:** Ensure the flourish connects naturally to the letterform.

### K123 — Ink blot typography

**Definition and implementation:** Grow multiple irregular ink patches that reveal glyphs through an alpha matte, allowing patches to merge.

**Best application:** Organic reveals.

**Quality guardrail:** Texture edges and avoid artificial perfect circles.

### K124 — Sketch-to-solid

**Definition and implementation:** Show rough draft contours, then align and resolve into a clean filled version of the same word.

**Best application:** Design and invention narratives.

**Quality guardrail:** Match underlying glyph shapes.

### K125 — Hand-drawn arrow choreography

**Definition and implementation:** Draw curved or angular arrows in sequence, with arrowheads following the line and pointing to specific words.

**Best application:** Explanatory hierarchy.

**Quality guardrail:** Every arrow should have a clear target.

## Category 18 — Mixed media and layers (K126–K135)

**Production standard:** Use separate transparent PNG/SVG or tracked alpha assets, texture layers, mattes and physically consistent shadows. Avoid flattened AI-generated layouts as the finished video.

### K126 — Sticker peel typography

**Definition and implementation:** Represent a text-bearing sticker lifting from a corner with curved geometry, backside and moving contact shadow.

**Best application:** Product labels.

**Quality guardrail:** Keep the peel attached at a believable hinge.

### K127 — Paper crumple type

**Definition and implementation:** Warp a paper texture and its printed word together with creases, then unfold toward a planar state.

**Best application:** Craft transitions.

**Quality guardrail:** Text must follow the paper deformation.

### K128 — Cutout shadow separation

**Definition and implementation:** Animate a cutout word and its cast shadow independently according to height and light direction.

**Best application:** Layered editorial graphics.

**Quality guardrail:** Shadow softness and offset should track separation.

### K129 — Photographic letter window

**Definition and implementation:** Fill large glyph silhouettes with actual moving photography or video, optionally pan the material independently.

**Best application:** Mixed media.

**Quality guardrail:** Choose recognizable imagery and readable letter shapes.

### K130 — Layered paper extrusion

**Definition and implementation:** Stack multiple slightly offset cut-paper glyph silhouettes with visible edges and contact shadows.

**Best application:** Crafted depth.

**Quality guardrail:** Use consistent light and restrained offsets.

### K131 — Tape-on caption

**Definition and implementation:** Attach a paper caption to a surface using independently animated translucent tape strips with shadows.

**Best application:** Documentary collage.

**Quality guardrail:** Tape should overlap the paper edges convincingly.

### K132 — Folded corner reveal

**Definition and implementation:** Animate the corner of a paper layer folding back, with its reverse face and shadow revealing underlying text.

**Best application:** Editorial transitions.

**Quality guardrail:** Respect the fold crease and perspective.

### K133 — Foreground silhouette mask

**Definition and implementation:** Composite text behind a transparent subject cutout or tracked matte while keeping other type in front.

**Best application:** People and product shots.

**Quality guardrail:** Check edge fidelity and temporal matte stability.

### K134 — Print registration shift

**Definition and implementation:** Offset separate simulated ink channels, then slide them into registration or retain a controlled misprint.

**Best application:** Print-inspired transitions.

**Quality guardrail:** Avoid excessive chromatic jitter.

### K135 — Collage typography assembly

**Definition and implementation:** Assemble individually cut glyphs, fragments and paper layers with distinct trajectories and textures.

**Best application:** Expressive titles.

**Quality guardrail:** Preserve semantic reading order and visual balance.

## Category 19 — Commercial and luxury typography (K136–K145)

**Production standard:** Use clean typography, restrained movement, accurate product imagery and realistic lighting. Give material and product details room to breathe; avoid generic neon effects.

### K136 — Perfume mist typography

**Definition and implementation:** Reveal thin or serif lettering through a soft evolving translucent mist matte with subtle particulate motion.

**Best application:** Fragrance campaigns.

**Quality guardrail:** Keep text sharp once the mist clears.

### K137 — Specular serif

**Definition and implementation:** Move a narrow metallic highlight across serif glyphs using a clipped gradient and stable base shading.

**Best application:** Jewelry and luxury.

**Quality guardrail:** Use a restrained highlight, not continuous flashing.

### K138 — Jewelry sparkle lettering

**Definition and implementation:** Add sparse brief star highlights at plausible reflective edges of metallic text, synchronized to light movement.

**Best application:** Premium reveals.

**Quality guardrail:** Avoid a constant shower of sparkles.

### K139 — Architectural extrusion

**Definition and implementation:** Extrude letter geometry into substantial 3D forms with perspective, directional lighting and grounded shadows.

**Best application:** Architectural and luxury titles.

**Quality guardrail:** Ensure depth obeys camera geometry.

### K140 — Debossed surface reveal

**Definition and implementation:** Use recessed glyph geometry or a normal-map simulation and move raking light across it to expose the imprint.

**Best application:** Leather and metal branding.

**Quality guardrail:** Distinguish recessed from raised lettering.

### K141 — Silk ribbon typography

**Definition and implementation:** Map text onto a flowing ribbon surface and deform glyphs with the ribbon's curvature and perspective.

**Best application:** Fashion and fragrance.

**Quality guardrail:** Keep key text visible during folds.

### K142 — Luxury monogram build

**Definition and implementation:** Assemble interlocking initials with carefully aligned strokes, followed by a restrained wordmark reveal.

**Best application:** Brand identity.

**Quality guardrail:** Use intentional monogram geometry rather than arbitrary overlap.

### K143 — Product pedestal typography

**Definition and implementation:** Raise text behind a product silhouette or pedestal using depth masks and matching lighting.

**Best application:** Hero product shots.

**Quality guardrail:** Avoid covering key product features.

### K144 — Glass refraction lettering

**Definition and implementation:** Distort the portion of a title seen through a moving transparent lens using a displacement field and edge highlights.

**Best application:** Glass products.

**Quality guardrail:** Preserve continuity outside the refractive region.

### K145 — Signature brand lockup

**Definition and implementation:** Reveal primary wordmark, supporting rule or monogram, then descriptor in a precisely aligned hierarchy.

**Best application:** End cards.

**Quality guardrail:** Honor brand clear space and approved typography.

## Category 20 — High-energy and viral typography (K146–K155)

**Production standard:** Use energetic movement only at story beats. Start with 0.12–0.4 s accents, avoid repetitive high-contrast flashes, and keep the readable hold longer than the animation itself.

### K146 — Impact frame typography

**Definition and implementation:** Insert a very brief contrasting typographic accent on a meaningful beat, then return to the main composition.

**Best application:** Pattern interrupts.

**Quality guardrail:** Avoid repetitive flashes and use accessible contrast transitions.

### K147 — Word ricochet

**Definition and implementation:** Move a word between virtual boundaries with impact-driven direction changes and damped rebounds.

**Best application:** Playful high-energy motion.

**Quality guardrail:** Keep the word inside frame during essential reading.

### K148 — Rapid contrast switch

**Definition and implementation:** Invert text and background colors on selected beats while retaining position and readability.

**Best application:** Music and sports.

**Quality guardrail:** Avoid rapid flashing or unsafe luminance changes.

### K149 — Letter cascade

**Definition and implementation:** Drop or slide glyphs in successive order into a measured layout, optionally with staggered settling.

**Best application:** Rhythmic titles.

**Quality guardrail:** Keep the final baseline aligned.

### K150 — Jump-cut typography

**Definition and implementation:** Change word position, scale or orientation in discrete editorial cuts rather than continuous interpolation.

**Best application:** Punchy hooks.

**Quality guardrail:** Use intentional framing and maintain continuity of meaning.

### K151 — Rebound zoom

**Definition and implementation:** Zoom a title past its target scale, then damp back to the intended size.

**Best application:** Impact and emphasis.

**Quality guardrail:** Use a crisp resting state.

### K152 — Directional smear

**Definition and implementation:** Create a directional streak or repeated silhouettes following the word's velocity, fading behind the moving glyphs.

**Best application:** Speed transitions.

**Quality guardrail:** Do not use a fixed shadow as a substitute for velocity-dependent smear.

### K153 — Beat subdivision text

**Definition and implementation:** Assign distinct text accents to subdivisions of a beat grid or narration rhythm.

**Best application:** Music-driven graphics.

**Quality guardrail:** Synchronize to actual audio markers.

### K154 — Text shock ring

**Definition and implementation:** Expand rings from a typographic impact origin while fading their opacity and optionally deforming nearby letters.

**Best application:** Visual emphasis.

**Quality guardrail:** Keep rings subordinate to the word.

### K155 — Frame-breaking typography

**Definition and implementation:** Scale a title beyond the canvas boundaries intentionally, cropping selected edges for graphic impact.

**Best application:** Bold posters and hooks.

**Quality guardrail:** Show the readable word before or after the crop.

## Category 21 — Transitions and morphs (K156–K165)

**Production standard:** Match glyph identities or complementary masks between states. Use a 0.35–0.9 s transition as a starting point and verify that both endpoint compositions are intentional.

### K156 — Letter-to-line morph

**Definition and implementation:** Compress glyph geometry vertically into a thin line or interpolate outlines into a shared line shape, then use it as a transition.

**Best application:** Minimal transitions.

**Quality guardrail:** A scale collapse is a simulation, not true path morphing.

### K157 — Word-to-particle dissolve

**Definition and implementation:** Sample the glyph alpha mask into particles and animate outward trajectories with fading and depth variation.

**Best application:** Disintegration metaphors.

**Quality guardrail:** Particles should originate from actual glyph positions.

### K158 — Particle-to-word assembly

**Definition and implementation:** Move particles from scattered positions into a sampled text silhouette, then resolve into solid type.

**Best application:** Reconstruction reveals.

**Quality guardrail:** Maintain density sufficient to define the word.

### K159 — Typographic perspective tunnel

**Definition and implementation:** Advance through repeated projected text planes toward a vanishing point with depth-based scale and fade.

**Best application:** Immersive motion.

**Quality guardrail:** Avoid uncontrolled zoom jitter.

### K160 — Letter tile rotation

**Definition and implementation:** Split a glyph composition into tiles and rotate each tile in 3D or simulated perspective, reconstructing the word.

**Best application:** Modular transitions.

**Quality guardrail:** Final tile edges must align without seams.

### K161 — Interlocking word transition

**Definition and implementation:** Use complementary mattes or matched geometry to slide two word states through one another without unwanted overlap.

**Best application:** Phrase changes.

**Quality guardrail:** Keep the outgoing and incoming states identifiable.

### K162 — Type-to-circle transition

**Definition and implementation:** Map a linear word into circular glyph positions with tangent rotation and matched character identity.

**Best application:** Orbital introductions.

**Quality guardrail:** Adjust tracking for circumference.

### K163 — Typographic accordion

**Definition and implementation:** Compress or expand text-bearing panels along alternating folds, controlling hinge orientation and spacing.

**Best application:** Graphic transitions.

**Quality guardrail:** Maintain coherent fold order and readable end state.

### K164 — Continuous baseline transition

**Definition and implementation:** Keep a common baseline or guide line while old text exits and new text enters using coordinated masks.

**Best application:** Elegant editorial changes.

**Quality guardrail:** Align optical baselines across typefaces.

### K165 — Final brand convergence

**Definition and implementation:** Bring separate graphic elements, letters and accents toward a final approved brand lockup with coordinated easing.

**Best application:** Commercial endings.

**Quality guardrail:** Finish cleanly with adequate logo hold and no leftover artifacts.

---

**End of reference.** 165 entries. Use this library alongside the companion reference; do not treat these descriptions as installed software presets or as a guarantee of render capability.
