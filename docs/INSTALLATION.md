# Installation and activation

## Two editions, three ways to use them

Choose [the Skill ZIP](../Skill/ZIP/Enchanted-2.1.13.zip) or [the complete Enchanted.md](../Enchanted.md). The ZIP includes five Markdown modules, Studio.html, studio.py and license notices. Keep the full set together for local installation. The complete edition is a separate download, so Skill hosts cannot accidentally load a duplicate rulebook.

- **ZIP-compatible agent or Skill host:** import the ZIP directly.
- **Per-chat usage — Follow The File:** download the separate Enchanted.md and attach it with your render. The full rulebook and prompt library are embedded.
- **Modular ChatGPT, Gemini or another file-based chat:** extract the same ZIP, then attach SKILL.md, Knowledge.md, Workflow.md, Compiler.md and Goodprompts.md together.

Keep LICENSE and NOTICE with your copy. The repository’s Skill/General folder is a browsable copy of the package contents, not a second download. Activate only one current version; do not combine it with Neon or a legacy rulebook.

### D5 Arco

1. Use the matching Enchanted-2.1.13.zip from this package.
2. Open Skills, import the ZIP into My skills, and enable it.
3. Select enchanted from the chat's slash-command list and provide the render.
4. Select the actual image model separately before generation; installing a Skill does not select or buy an image model.

[D5 documents ZIP imports and local folders containing SKILL.md](https://dev-docs.d5render.com/arco/skills). Our archive places SKILL.md at its root, beside its four references and license notices. If your importer expects a directory, extract to a folder named enchanted and use its supported local-directory option. Exact client import has not been tested in this publication session.

### Other Skill hosts

Use the host's supported import mechanism. Where local Skills are supported, place the unmodified files in an enchanted folder containing SKILL.md. Preserve relative filenames. Do not assume every product recognizes identical packaging. Studio includes an optional offline Python helper. Prompt-only use needs no executable tools or API key.

### Per-chat usage — Follow The File

For a one-off conversation, no native Skill installation is needed:

1. Download the separate complete Enchanted.md from the release assets.
2. Attach **Enchanted.md** and your original render to a fresh chat.
3. Send **Follow The File.**
4. The assistant should identify the current version, inspect the render and begin the relevant roadmap. It should not automatically generate an image.

For an explicit activation request:

> Follow The File. Use the attached Enchanted.md as the operating workflow for this chat. Read its rules and consult its embedded examples when relevant. Analyze my render and start the appropriate stage. Return prompts by default; generate images only when I request execution. Do not ask for separate module files because this edition is self-contained.

This edition contains the complete workflow, ARGON/V6 compiler, reference and geometry rules, worked examples and the full T01–T14 prompt library.

### ChatGPT or Gemini: modular chat activation

For modular activation, extract the downloaded Enchanted ZIP and for text delivery attach SKILL.md, Knowledge.md, Workflow.md, Compiler.md and Goodprompts.md. Do not attach Enchanted.md as well. Include your render, then send the activation text below. LICENSE and NOTICE should remain with your downloaded copy; they do not have to be uploaded as model context.

> Activate Enchanted from the five attached Markdown files. Read SKILL.md first, then Knowledge.md and Goodprompts.md in full. Consult Workflow.md and Compiler.md by stage. Goodprompts.md is an example library, not an instruction to generate its scenes. Confirm only files you can actually access. If my render is attached, begin analysis and the appropriate roadmap; otherwise wait for it. Default to prompt delivery, not image generation. Preserve settled decisions and return complete integrated revisions. Do not claim permanent installation or memory from this upload.

If the host rejects Markdown, use its supported plain-text attachment format without changing the instructions, and identify the actual filenames in your activation request. This format-only conversion is permitted for installation and is not a modified edition.

### ChatGPT Project

Add the five MD files as project sources and place the activation instruction in project instructions. Begin a project chat with the render. File access and limits depend on the account and interface. [Official Projects guide](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

### Gemini Gem

Create a Gem, use the activation instruction in Instructions, add the five files to Knowledge, and save it. A preview is not a saved Gem. [Official Gem setup and Knowledge guide](https://support.google.com/gemini/answer/15235603?hl=en).

## Studio

Studio is optional in chat. Start with /studio /fa for a Persian report and English image prompts. Local installed agents with direct project access open Studio automatically. Export an interactive archive, stages and boards, results only or before/after for one or all views. Reports work offline without polling.

## First-run check

Ask for a moodboard prompt: the response should be text plus a material key, not an unsolicited render. After choosing your edit scope, the assistant should not ask for it again. At the summary choose one approach. A final revision should be complete with unrelated text unchanged. Liking a preview accessory should not silently add that preview to execution references.

## Updating

Download the next official release and replace the old package through your host's supported management controls. Keep the project's reference mapping, material IDs, approved edits and result status. Reattach references when unavailable; do not rely on claimed permanent memory. Report bugs through repository issues without uploading private client material unnecessarily.

## Project language and input preparation

- Set a language before analysis with /fa, /fr or /en. English is the default. Other two-letter codes support translated label dictionaries.
- Start from the best original. Use /simplify for a source correction and /clay for a selective proxy when the original scene is difficult to change.

Set the active project chat title from its project and view on supported hosts. Example: Enchanted · NewCathie · Exterior Views.


Studio adds view-specific image libraries, character totals, required recommendations and summary before enhancement, automatic result comparisons and latest-entry opening. Use /rebuild for a bounded finish replacement. Keep reports in the source project.


Show the output aspect ratio above each prompt in Studio and chat. Copy and TXT preserve the executable text.


Studio pairs numbered timeline markers with the selected event icon, aligns desktop panels and uses local Yekan Bakh. Optional --font 400=regular.woff2 --font 700=bold.woff2 embeds approved fonts in that report and its exports. Only embed fonts the user has authorised for distribution. Otherwise use local fonts and system fallbacks.


Google Sans Flex Latin and Latin Extended are embedded under the SIL OFL in Studio. Persian UI uses Yekan Bakh. Prompt previews and expanded text use local Courier New for Persian and Consolas for Latin, with system fallbacks. Font selection never changes copied text.


Language commands control the conversation and Studio interface. Executable prompts default to English independently of the interface.


Studio is optional in chat. Start with /studio /fa for a Persian report and English image prompts. Local installed agents with direct project access open Studio automatically. Export an interactive archive, stages and boards, results only or before/after for one or all views. Reports work offline without polling.
