# Goodprompts — Material library and prompt examples

Reviewed: 2026-12-11

## Scope and status

Material-library inventory for Enchanted and MosaX Prime. This is a list of usable material descriptions and review results, not a batch-generation instruction.

- **Existing Enchanted:** 15 material entries, retained unchanged from section 4 of the current source. Established as successful by the user; not regenerated in this review.
- **New studies:** all 16 supplied PNGs were visually inspected. All are usable as material studies, with fidelity notes below. No automatic prompt rewrite is warranted from this batch.
- These results do **not** validate geometry preservation, seamless tiling, overlap handling or material transfer inside a full MosaX scene. One successful sample is not a repeatability test.
- The new descriptions below are catalogue summaries, not replacements for the original M01–M16 test prompts in the chat. The folder contains images and a ZIP, not the executed prompt logs; exact generation settings and whether references were attached are unverified.

## Existing in Enchanted — retain unchanged

Provenance: Enchanted 2.0.1, section 4. The retained wording is reproduced here; the original file is not a runtime dependency.

| ID | Material | Existing description | Context and safeguards |
|---|---|---|---|
| E01 | Fine plush bouclé | Dense small irregular yarn loops, soft nubby relief, credible stitching, local compression at seams and contact points, restrained matte fibre response. | Upholstery only where selected. Preserve silhouette and cushioning. No teddy fur, giant loops, inflated seats or rope-like texture. Outdoor use requires an explicitly suitable reference, not an indoor assumption. |
| E02 | Shag | Dense soft medium-to-long cut pile, fine irregular fibres, subtle directional variation, gently crushed areas beneath load, softly resolved tips and believable edge thickness. | Consider lounge/bedroom comfort and clearance. Do not default under dining chairs, rolling task chairs, doors or wet/outdoor areas. No spaghetti strands, rope loops, animal fur, huge thickness or altered rug footprint. |
| E03 | Low-pile wool / flatweave | Closely woven fine yarns, restrained irregularity, low compact surface, thin stable edges, subtle directional weave and credible furniture compression. | Good default for dining/study and circulation when consistent with source. Do not promise performance or accessibility from an image alone. |
| E04 | Fine cashmere | Fine closely woven soft textile, delicate surface nap, supple natural weight, quiet folds and modest fringe only if present or requested. | No knitted cables, bulky fleece, thick rope fringe or ballooning cloth. Fibre identity is an intended material, not visually provable. |
| E05 | Linen / sheer curtain | Fine open weave, subtle slubs, warm or neutral colour from reference, gravity-led folds, soft light transmission with retained texture and modest reflections. | Preserve existing width, track, hem, folds and extent unless changed explicitly. More translucency does not authorise more sunlight or a taller window. |
| E06 | Cotton terry | Dense fine absorbent-looking cotton loops, soft matte response, realistic folded weight and modest edge thickness. | Keep towels, mats and wearable robes distinct. Robe: shoulders, two sleeves, collar, overlapping front and belt where required. No shapeless towel substituted for a garment. |
| E07 | Woven upholstery | Fine interlaced yarns at furniture scale, slight thread variation, restrained nap, plausible seams and seat-contact compression. | Preserve exact upholstery/frame boundary. Do not turn chair timber into fabric. |
| E08 | Outdoor performance weave | Tight fine matte weave, firm but comfortable cushion structure, realistic piping, seams and gentle compression. | Keep outdoor fabrics and rug treatments separate from indoor bouclé/shag. Do not claim weather resistance certification from appearance. |
| E09 | Oak / walnut / other timber | Describe observed base tone, undertone, pore character, straight/cathedral grain, natural variation and surface sheen separately. | Species or brand only if supplied/verified. Preserve panel-by-panel grain direction, plank width, seam positions and UV scale. No mirrored repeated grain, orange varnish or heavy bump. |
| E10 | Brushed brass | Reference-matched golden brass base, fine directional brushing, satin highlights and controlled roughness under local light. | Actual swatch governs warm/cool and saturation. No automatic brown antique, copper, silver or neon yellow. Apply only to designated metal parts; preserve white ceramics. |
| E11 | Honed travertine | Fine mineral clouding, subtle natural pores, restrained sedimentary variation, low diffuse sheen and gently resolved surface. | Match observed cut and pore character. No giant pits, dirty cavities or invented stripes. Keep existing joints and stone thickness. |
| E12 | Subtle quartz | Fine mineral structure, restrained cloudy variation and faint low-contrast veins where present, smooth surface and controlled reflections. | No dramatic marble veins unless the sample contains them; preserve edges, cut-outs and slab boundaries. |
| E13 | Painted wall / ceiling | Smooth matte or low-sheen paint with fine, nearly imperceptible roller-scale texture and soft continuous light falloff. | Do not add stucco, concrete or plaster relief to smooth paint. Fix blotchy shading without flattening all tonal variation. |
| E14 | Glass / mirror | Plausible reflected and transmitted detail, retained brightness differences, restrained surface reflections and spatially coherent reflected geometry. | No invisible glazing, perfect mirror everywhere, duplicated people or invented rooms. Preserve borders, displays and frame positions. |
| E15 | Acoustic fabric | Fine dark woven texture with restrained shadow detail and matte response. | Preserve dark value and speaker outlines; no featureless crushed black or automatic grey recolouring. |

## New material studies — visually reviewed

Original image filenames correspond to M01–M16. These images are not bundled; the review below is inherited documentation, not a new inspection by the current agent. PASS means usable material appearance in the inspected image, not exact reproduction of the reference photograph.

| ID | Material | Useful material characteristics | Review |
|---|---|---|---|
| M01 | Chestnut brown leather | Fine irregular pebbled grain, supple folds and restrained satin highlights. | PASS. Grain is somewhat more pronounced than the reference. |
| M02 | Ochre suede | Dense short matte nap, brushed tonal variation and softly fibrous cut edges. | PASS. Roll arrangement differs; material character is convincing. |
| M03 | Forest green velvet | Dense short pile, directional sheen and heavy flowing folds. | PASS. Stronger crest highlights than the reference; still reads as velvet. |
| M04 | Red brick and mortar | Sandy brick faces, shallow pits, varied terracotta tones and recessed granular mortar. | PASS. Courses and joints remain readable in this study. |
| M05 | Satin facade cladding | Flat copper-orange and charcoal panels, quiet satin response and narrow open joints. | PASS. Appearance category only; exact panel composition is unverified. |
| M06 | Board-formed concrete | Pale mineral concrete, delicate horizontal timber impressions, tie holes and construction joints. | PASS. Formwork relief reads clearly without becoming wood. |
| M07 | Pitted cast concrete | Fine grey cement matrix, irregular air voids and small mineral flecks. | PASS. Less densely pitted than the reference; suitable for this variant. |
| M08 | Smooth cloudy mineral wall finish | Smooth matte warm-beige finish with broad faint trowel clouds and minimal relief. | PASS. Distinct from plain paint and rough plaster. |
| M09 | Rustic fine-relief plaster | Warm greige sandy surface with shallow trowel ridges and sparse drag marks. | PASS WITH NOTE. Softer and less rugged than the reference; use as a subtle rustic finish, not an exact roughness match. |
| M10 | Cream marble with burgundy veining | Cream mineral fields, branching plum-brown veins and restrained polished reflections. | PASS WITH NOTE. Veining is finer and more distributed than the broad reference veins; exact pattern-scale matching is not validated. |
| M11 | Finely brushed silver metal | Fine parallel brushing, directional satin highlights and crisp thin edges. | PASS. Clearly differentiated from the unbrushed samples. |
| M12 | Smooth satin silver metal | Smooth unbrushed silver face with broad, indistinct reflection gradients. | PASS. Do not label as mirror-polished chrome. |
| M13 | Mirror-polished chrome | Neutral silver mirror response, curved coherent highlight bands and deep studio reflections. | PASS. Reflections follow the curved form convincingly. |
| M14 | Fine satin grey panel | Uniform cool silver-grey face with extremely fine microtexture and muted sheen. | PASS. Exact substrate/coating is unverified; retain an appearance-based name. |
| M15 | Honed grey stone-look surface | Smoky-grey mineral clouding, sparse fine white veins and a low-satin finish. | PASS. Exact natural stone, ceramic or composite identity is unverified. |
| M16 | Glossy white marble-look ceramic | Warm-white glazed surface, fine grey veins beneath the glaze and separate window reflections. | PASS WITH NOTE. Edges are more pillowed than the reference; gloss and ceramic character pass, exact edge-profile fidelity does not. |

## Adaptation in Enchanted and Prime

Keep the established Enchanted wording intact. Keep the original new test prompts as the baseline for further tests; do not silently relabel revised wording as tested.

When compiling scene-specific prompts, use material behaviour without importing the sample's composition, sample colours, studio lighting, lamps, window, cabinet or tabletop unless those properties are explicitly selected for the target. Geometry and appearance authority are assigned per region in Prime's approved roadmap. Preserve the selected authority's joints, seams, continuity and feature scale; a texture sample does not authorise new seams or altered object shape.

M08 and M09 are distinct smooth-cloudy and shallow-relief wall finishes. M11, M12, M13 and M14 are distinct brushed, smooth satin, mirror-polished and fine-microtexture appearances. M10 and M15 are separate stone-pattern families; neither replaces Enchanted's subtle quartz or travertine entry.

For exact reference matching, revisit only M09 relief intensity, M10 vein scale, and M16 edge profile. These are review notes, not newly tested prompt revisions.


## Evidence and selection index

Package release 2.0.3. E01–E15 retain author-reported successful material wording unchanged. M01–M16 are reviewed appearance summaries, NOT recovered execution logs. Their PASS labels describe the earlier documented review only. No source study images are included in this text-only package. Do not claim to have viewed them.

The following templates and local modules are copied verbatim from Enchanted 2.0.1 for provenance. They are NOT complete validated ARGON/V6 scene runs. Placeholder-bearing templates must be resolved, reconciled with current Compiler rules and measured before delivery. No hidden or invented successful prompt history is supplied.

Select by task:
- Material extraction/board/LOCAL MATERIALS: E01–E15 and relevant M01–M16.
- Board composition: T01.
- Conservative final prompt shape: T02; adapt reconstruction language to the requested variant.
- Local containment: T03 is internal compiler vocabulary, NOT an extra annex to paste into a final prompt.
- Explicit sofa replacement: T04; example ivory/navy is not a default palette.
- Synthetic context study: T05.
- Approved context integration: T06; use current standard final headings rather than copying alternate historical headings unchanged.
- Recess/window repair: X01.
- Other bounded local repairs: X02.

No complete successful-scene prompt is currently included. Add future tested prompts here with exact executed text, source/reference roles, model/settings if known, observed outcome and limitations; do not label a rewritten approximation as tested.

## T01 — Material board template

```text
Create a premium PHOTOGRAPHIC MATERIAL MOODBOARD for [project / room].
It must look like real material samples carefully arranged and photographed,
with tactile depth and restrained editorial styling.

REFERENCE ROLES
[Image numbers and their permitted roles; no filenames or paths.]
The source room guides material relevance and palette only, not board layout.
Original texture references govern their specified swatches.
Do not copy reference text, objects or incorrect product claims.

COMPOSITION
[Aspect ratio, dominant samples, smaller secondary samples, legend position.]
Give primary materials generous readable areas. Layer physical samples with
believable thickness and contact shadows. Let textile pieces fold and drape
naturally. Keep an unobscured representative area of every sample.
[Optional restrained edge styling appropriate to the project.]

MATERIALS — STABLE IDS
[For every swatch: ID, application, extracted visual description, permitted
colour authority, realistic scale and key exclusions.]
Keep [specific similar materials] visibly distinct.

PHOTOGRAPHY
Soft directional illumination, neutral sample colour, gentle dimensional
shadows and realistic material-specific reflections. Natural textile fibres
and edge softness at plausible scale. No universal amber filter.

LEGEND
[Exact short title and short ID-to-application labels.]
Readable typography, restrained hierarchy and concise descriptions.
No invented text or specifications. If long copy cannot render reliably,
use IDs and short labels only; the accompanying written key carries detail.

AVOID
Flat digital swatch collage, texture-pasted cards, generic drop shadows,
uniform bevels, washed-out finishes, tiny dense text, giant empty header,
plastic textiles, oversized loops, invented materials and excessive props.
```

## T02 — Compact V6 template

```text
EDIT OBJECTIVE
Retouch Image 1 like an existing photograph, not a rebuilt scene. Fidelity first.
REFERENCE ROLES — STRICT AUTHORITY
[Actual source and scoped reference roles; explicit colour exceptions.] Import no reference room, objects or light beyond assigned roles.
ABSOLUTE CAMERA AND GEOMETRY LOCK
Preserve camera position/height/angle, FOV, vanishing points, crop/aspect, cutoffs and proportions. No zoom, reframing, widening or auto-fit for object edits. Keep [observed structural anchors]. Lock all object identities, counts, dimensions, silhouettes and positions except each named local change; all other properties of edited objects remain locked.
MATERIAL BOUNDARIES AND MAPPING LOCK
Keep material borders, panel grain direction, seams, joints and texture scale. Finishes never change geometry; no remapping or global tint.
LOCAL MATERIALS
[Concise extracted descriptions mapped to actual surfaces and references, once each.]
AUTHORISED LOCAL EDITS
[Numbered entries: exact object and operation, followed immediately by its protected position/size/boundaries/neighbours; exact approved counts and attachments.]
LIGHTING AND EXPOSURE LOCK
Preserve exposure, white balance, daylight, fixture levels/positions and sun/shadow footprints. No new sun, relighting or brightening. Only necessary local contact/reflection updates within the named edits.
PHOTOGRAPHIC AUTHENTICITY / ANTI-AI-SLOP
Plausible roughness, scaled texture, contact shadows, coherent glass and optical softness. No HDR, cinematic grade, uniform sharpening, exaggerated bump, plastic fabrics, invented dirt, people/props or watermark. Preserve existing text unless expressly changed.
FINAL SOURCE-FIDELITY CHECK
[Brief checks of vulnerable structural anchors and key authorised outcomes; do not repeat the full material/edit inventory.]
```

## T03 — Internal containment vocabulary

```text
LOCAL EDIT BOUNDARIES AND SPILLOVER CONTROL
Only the listed target surfaces/regions may receive their named changes.
No operation grants permission to refine unrelated objects or adjacent geometry.
[E01: exact target; permitted attributes/region; protected edge/neighbours;
fixed geometry anchors; allowed dependent effects; specific acceptance test.]
[Repeat for each actual edit, or define material-only regions if no local edits.]
Preserve occlusion order and all protected boundaries. Do not use texture,
colour, new objects or softened shading to cover, fill or visually flatten an
architectural recess. Keep the depth-defining edges and shading transitions.
Any necessary contact-shadow/reflection change is confined to the named effect
region under the original lighting; it is not permission to alter the scene.
Outside these regions preserve source content. With a verified masking or
compositing workflow, retain unedited pixels from the source outside the
edit/effect masks; a text-only request cannot guarantee pixel identity.
```

## T04 — Author-approved sofa direction

```text
Replace the weak sofa with ONE premium PLUMP, soft, rounded, inviting and comfortable L-shaped/chaise sofa.

Ivory bouclé upholstery with thick, pillowy, softly compressed seats, believable seams and natural fabric texture.

Selected cushions in deep muted Navy from the material board; remaining pillows in ivory.

Preserve the original sofa footprint, L/chaise configuration, position and orientation. Maintain the existing passage clearance.
```

## T05 — Synthetic street context template

```text
Create a believable documentary architectural STREET CONTEXT STUDY for
[location/type of neighbourhood]. This is a synthetic environment reference.
Use [frontal/oblique] perspective at [camera elevation], compatible with the
provided target view, with [aspect ratio] framing and plausible street depth.
Include a simple placeholder building of [total storeys including ground],
[approximate frontage proportion and use]. Its facade design is secondary.
Preserve these broad site relationships: [left neighbour, right neighbour,
alley/setback where evidenced, ground line and street width relationship].
Concentrate on convincing surrounding buildings, sidewalks, ground contact,
ordinary context-appropriate vehicles/people, [selected infrastructure],
distance-related detail and coherent [approved lighting/weather].
Use natural optical rendering, believable scale and restrained irregularity.
No elaborate hero-facade design, generic luxury district, HDR, artificial
symmetry, watermark or diagram annotations. Do not imply this is a real site.
```

## T06 — Reality Integration template

```text
Create a believable architectural street photograph using [image numbers and assigned roles].
MODE: REALITY-INTEGRATION.

BUILDING AND CAMERA — [master image number]
Keep the target building's exact design, total floor count, width-to-height
proportions, openings, balconies, recesses, projections, ground-floor layout,
roofline and material boundaries. Preserve its camera, viewpoint, perspective,
aspect ratio and subject framing. Do not enlarge, stretch, compress, redesign
or switch to the context photograph's camera.

CONTEXT AND SCALE — [plate and approved guide]
Reconstruct ONLY [approved environment regions] with [specific street character].
Use the approved guide ONLY to size neighbours, vehicles, sidewalk and trees
relative to the fixed source building. Preserve source screen-space size,
position and ground-contact anchors. Fit additions within the current framing;
use natural edge crops, never move the target or camera to create room.
Never copy the plate's original subject building or hybridise its facade with
the target. Preserve [explicit retained site regions].
[Allowed foreground occlusion, count/location constraints and proxy anchors.]
Keep street-ground contact, entrance access and apparent storey scale credible.
Scale markings are guides only: no coloured boxes, arrows or labels in output.

MATERIALS
[Source or named board/swatch authority, exact surfaces, mapping locks.]

LIGHTING
[One explicit authority: preserve source OR approved new coherent conditions.]
Match illumination, contact shadows, glass reflections and exposure across
building and context. Do not leave incompatible lighting on the inserted subject.

PHOTOGRAPHIC FINISH
Natural roughness, restrained texture, plausible reflections, optical softness
and distance-dependent detail. No HDR, cinematic grading or uniform sharpening.
Preserve architecture; do not add weathering/damage to the target unless approved.

FINAL CHECK
Same target design and camera; correct floor count and proportions; accepted
relative scale and ground contact; plausible environment; no hybrid facade;
no annotation residue; coherent lighting and physically plausible occlusion.
```

## X01 — Recess and deep-window example

For the problematic interior example, define distinct targets instead of treating the whole window rectangle as one editable region:

- **Frame finish:** only the visible frame members; preserve their widths, mullions, contours, joints and original recessed plane. The dark-oak sample controls colour/grain/sheen only.
- **Exterior view:** only visible exterior content behind glazing, clipped by existing frame, curtains and opening occlusion. Do not insert the neighbour onto the plaster reveals or infer a larger glass aperture.
- **Protected depth:** both side reveals, head reveal, sill depth, wall-opening boundary and frame setback. Keep their projected edges and depth-defining shading. If wall paint also changes, it is a separate material-only operation, not permission to fill or flatten the recess.
- **Optical effects:** retain plausible glass transmission and source reflections; update only context-dependent reflections that are necessary and explicitly scoped. Never erase glazing to make the new neighbour readable.

Use this decomposition for alcoves, niches, doorways, balconies and inset cabinetry too. Protect the negative space and occlusion, not only named objects.

## X02 — Local edit patterns



- **Appliance face:** repair inside the existing opening; retain outer bounds, cabinetry and perspective. One coherent door, handle and control strip. No extra appliance, duplicate handle or invented brand.
- **Vent:** clarify louvers/slots inside its observed outer rectangle; no new opening or moved grille.
- **Curtain:** retain opening and track position; specify visible edge panels/hem if adding. A curtain does not imply a full-height hidden window.
- **Art:** change only the image inside an existing frame when requested; preserve frame, canvas dimensions and perspective. A new frame is a separate addition.
- **Exterior:** in PRESERVE-AND-ENHANCE, identify permitted distant gaps, eye level and occlusion; preserve near trees, fences, piers and glazing. In REALITY-INTEGRATION, use Workflow.md Reality Integration explicit environment scope instead. Never mix a blanket environment lock with authorised reconstruction.
- **People:** preserve by default. For an authorised replacement, retain screen position, scale, pose direction and coherent reflections; use ordinary context-appropriate clothing and anatomy.
- **Leaves:** only if requested, use a sparse irregular distribution mainly near planting/edges, natural scale and tiny contact shadows. Keep most ground unchanged. Counts such as 10–18 are scene-specific, not defaults; no litter, stains, autumn makeover or scattering pattern.
- **Cladding:** preserve every visible course and projected joint position. A sample governs finish, not number or width of courses. Do not copy the example's approximate count of 40 into other images.


Copyright (c) 2026 Dynamic Render Labs. Official use-only distribution. See the accompanying LICENSE and NOTICE; modifying the Enchanted system requires written permission. Project-specific output prompts may be customized.
