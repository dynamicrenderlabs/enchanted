# Interior tutorial: from raw render to a Sunburst result

This walkthrough follows Dynamic Render Labs' interior tutorial materials. It describes the historical **GPT Image Sunburst** route. The separate comparison gallery includes **Nano Banana 3** results from the author's later supplied collection. It is not a claim that the exact prompts or settings were identical across those runs.

## 1. Analyze the source

![Original interior](../assets/tutorial/raw.jpg)

Provide the original render and activate Enchanted. The assistant identifies the living/dining/kitchen scene, records camera and architectural anchors, and separates finish changes from geometry changes. The workflow begins with analysis rather than automatically rendering an image.

## 2. Set materials and build the board

The tutorial requests a selected cabinetry timber, a related but darker floor, fine bouclé on the sofa and dining chairs, navy cushions coordinated with the base cabinets, and a soft shag rug. Separate timber assignments remain distinct. If no material samples are available, a source-derived board is an option.

![Approved material board](../assets/tutorial/moodboard.jpg)

Generate the board only when requested, then check every material and ID. The accepted board consolidates raw finish references; the wood texture does not have to remain a separate final attachment merely because it helped build the board.

## 3. Assign references by property

| Final attachment | Role in this tutorial |
|---|---|
| Image 1 | Original render: camera, architecture and protected scene geometry |
| Image 2 | Approved board: assigned interior finishes |
| Image 3 | Furniture form: sofa, chairs and round glass coffee table; not the reference room's green palette |
| Image 4 | Material/texture of the already modeled building outside the window |
| Image 5 | Window-frame timber colour only; not a new window opening |

This ordering is specific to the tutorial, not a universal five-image requirement. A reference's authority is limited to the named property. The current Skill does not silently add an approved preview as another reference.

## 4. Set the edit scope

The tutorial also requests artwork, a toaster/outlet, pendant canopy and accessory/cushion styling. Enchanted summarizes these alongside additional suggestions for the oven, recessed lights and curtains. Select which suggestions to include; the demonstrated choice includes the user's edits and the proposed improvements. Current rules require explicit bounded placement for added props.

## 5. Compile and execute

Ask for the complete final prompt. Choose one approach at the edit summary. ARGON reconstructs artificial appearance more strongly. V6 stays closer to the source. Use Sunburst for the GPT route. Historical settings described in the narration were a 3:4 image, a provider-labeled 4K output and maximum precision through Hooshran. Those labels do not establish native resolution or an exact API quality/complexity mapping.

![Tutorial final image](../assets/tutorial/final.jpg)

The local screenshot transcription of the final prompt is visibly truncated. It is intentionally not presented here as a complete executable or exact successful prompt. Use the current Skill to compile a complete prompt for your own source and scope.

## 6. Review preview details without inheriting errors

The preview changed the dining table, pendant and framing. Some styling was attractive, but approval of the styling did not approve those other changes. Translate only selected accessory arrangements into the existing numbered edits and return the full revised prompt. Keep the approved source and existing reference roles.

## 7. Learn from the counter-vase failure

The author's repeated tests associated adding a new countertop vase with counter/camera drift; removing that request improved the result in that case. This is an observed project failure, not proof that every vase request or one particular word causes drift. Fit new objects to the existing support surface. When placement remains unstable, use an anchored proxy in the source scene or a supported local edit, rather than enlarging the counter or changing camera framing.

## 8. Finish carefully

The tutorial demonstrates a Photoshop colour-cast correction: sample an intended neutral wall, create a Solid Color layer, raise its brightness and use Divide blending. Treat this as a project-specific technique, not an automatic correction for every image. Mask and adjust strength where needed so intentional material colours survive. A pink cast is not an inevitable property of 4K.

Inspect the final framing, openings, furniture contacts, glazing, materials and light. A blocked or blank response should not be diagnosed from its position alone; editing and resending helped in the author's experience but is not a guaranteed remedy or a safety bypass.

The same interior appears as Shot 02 in the comparison gallery, including the author-supplied Nano Banana 3 result. Compare its furniture, materials and framing rather than assuming every change was identically requested across runs.

Continue with the [seven comparison sets](GALLERY.md), [platform guide](MODELS-AND-PLATFORMS.md) and [complete installation instructions](INSTALLATION.md).
