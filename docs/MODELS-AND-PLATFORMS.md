# Models, platforms and APIs

Availability reviewed on 2026-12-11. A conversation model writes the Enchanted prompt; an image model executes it. They may run in different applications. Select the exact image model and confirm reference-image editing, aspect ratio and output controls before spending credits.

## GPT route: choose Sunburst

Dynamic Render Labs recommends **GPT Image Sunburst** for the GPT execution route. OpenAI describes GPT-Image-2.6 Sunburst as a detailed image-generation/editing model and recommends it for demanding detail/layout/edit accuracy. [Model documentation](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst) · [Prompting guide](https://developers.openai.com/api/docs/guides/image-prompting).

The interior tutorial used a Sunburst workflow through Hooshran. Its provider label and settings are historical observations; the exact API snapshot was not preserved. Do not relabel those images as a particular newer snapshot. Begin with V6 if environmental fidelity is the priority; compare ARGON when stronger reconstruction is useful.

## Google route: Nano Banana 3

Select the exact **Nano Banana 3** model rather than relying on an abbreviated or similar product label. Google identifies Gemini, Google Flow and Google AI Studio / Gemini API as access paths, with feature availability varying by product. [Google announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/).

| Access path | Recommended role | Important distinction |
|---|---|---|
| [Google Flow](https://flow.google.com/) | Visual creation and targeted refinement | A web application, not a generic public API endpoint |
| [Gemini](https://gemini.google.com/) | Conversational image editing | Account limits and image-model access can vary |
| [Google AI Studio](https://aistudio.google.com/) | Model testing and developer workflow | Separate UI use from authenticated Gemini API integration |
| OpenAI API | Programmatic Sunburst execution | Choose the explicit Sunburst model ID; do not assume a generic GPT label means Sunburst |

Google's Flow announcement distinguishes native 1K/2K generation from upscaling up to 8K in that product. Do not describe every platform's 8K button as native generation. [Flow documentation announcement](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/).

## Multi-model applications

The following are useful candidate access platforms recommended for this workflow. They are not all interchangeable APIs, and this repository does not claim both target models are available in every account.

| Platform | Verified public evidence | How to use it with Enchanted |
|---|---|---|
| [D5 Arco](https://dev-docs.d5render.com/arco/) | Skill import, image-model selector and reference-based generation/editing | Import the Skill; confirm Sunburst or Nano Banana 3 is actually listed in your model menu. Public docs inspected did not name those exact model versions. |
| [Higgsfield](https://higgsfield.ai/blog/nano-banana-3-on-higgsfield) | Nano Banana 3 generation and reference editing announced | Select Nano Banana 3 in Image and provide the ordered references. Exact Sunburst access was not verified. |
| [Krea](https://www.krea.ai/models) | Nano Banana 3 appears in the model library | Choose the exact model and confirm the current reference/edit workflow. A generic ChatGPT model label is not proof of Sunburst. |
| [Hooshran](https://hooshran.app/dashboard/services/models-openai) | Author-reported Sunburst route used in the interior tutorial | Verify current model label, output controls and cost directly. Independent availability verification was not completed. |

For code integrations, use a provider's documented API rather than assuming a web application's model selector is an API. No API credentials, paid subscriptions or provider accounts are included with Enchanted. No affiliation or universal quality ranking is implied.

## Execution checklist

1. Use the complete final variant and exactly the assigned reference order.
2. Keep the source aspect ratio and framing; select pixel dimensions in platform settings.
3. Disable unrelated style presets, automatic reframing or extra prompt rewrites where the platform exposes those choices.
4. Preserve source, prompt, model label and settings with each result.
5. Inspect architecture and camera before judging textures. Compare several controlled results before attributing an improvement to a model or phrase.

Higher resolution cannot recover factual detail absent from the source. It may synthesize plausible texture. Neither model nor Enchanted guarantees pixel-identical geometry.
