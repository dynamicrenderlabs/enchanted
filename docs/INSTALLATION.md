# Installation and activation

## Two editions, three ways to use them

Choose [the Skill ZIP](https://github.com/dynamicrenderlabs/enchanted/releases/download/v2.1.3/Enchanted-2.1.3.zip) or [the complete Enchanted.md](https://github.com/dynamicrenderlabs/enchanted/releases/download/v2.1.3/Enchanted.md). The ZIP includes five Markdown modules, Studio.html, studio.py and license notices. Keep the full set together for local installation. The complete edition is a separate download, so Skill hosts cannot accidentally load a duplicate rulebook.

- **ZIP-compatible agent or Skill host:** import the ZIP directly.
- **Per-chat usage — Follow The File:** download the separate Enchanted.md and attach it with your render. The full rulebook and prompt library are embedded.
- **Modular ChatGPT, Gemini or another file-based chat:** extract the same ZIP, then attach SKILL.md, Knowledge.md, Workflow.md, Compiler.md and Goodprompts.md together.

Keep LICENSE and NOTICE with your copy. The repository’s Skill/General folder is a browsable copy of the package contents, not a second download. Activate only one current version; do not combine it with Neon or a legacy rulebook.

### D5 Arco

1. Download Enchanted-2.1.3.zip from the latest GitHub release.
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

## Studio delivery

The next update of an unmodified 2.1.2 Studio project uses the new timeline and retains project data. Custom templates are left untouched. Send `/lite` in chat for concise reports or `/normal` for standard replies. Both modes preserve full per-view analysis.

The host needs file tools and an interactive preview or an HTML download path. A host that only sees text can still run the workflow. Enchanted checks the current session without probing or assuming capabilities from the product name.

- Local Skill hosts use the included Studio.html and studio.py. The optional helper requires Python 3.9+ and the standard library. Run it on trusted project files only. It embeds images locally and makes no network requests.
- In Follow The File, the agent can extract the same two files from the marked blocks in Enchanted.md if it has access to the actual attachment and permitted file tools. It reuses the template for later changes. In a text-only session the agent delivers the analysis and prompts directly in chat.
- The five Markdown files alone provide the text workflow. For Studio, use the full ZIP or complete Enchanted.md. If a Skill importer does not accept HTML or Python, use the text workflow.
- Send results in the conversation. The agent updates the project record and rebuilds the page. Local refresh uses a companion marker where supported. Downloaded copies elsewhere remain snapshots. The chat action prepares a message to copy unless the host exposes a compatible chat bridge.
- Input ZIPs contain ordered JPEG images. PNG and other supported formats are encoded at 95% quality with a white background for transparency. Keep originals for any work that needs alpha. Review project files before sharing because they may include source images and prior revisions.

## First-run check

Ask for a moodboard prompt: the response should be text plus a material key, not an unsolicited render. After choosing your edit scope, the assistant should not ask for it again. At the summary choose one approach. A final revision should be complete with unrelated text unchanged. Liking a preview accessory should not silently add that preview to execution references.

## Updating

Download the next official release and replace the old package through your host's supported management controls. Keep the project's reference mapping, material IDs, approved edits and result status. Reattach references when unavailable; do not rely on claimed permanent memory. Report bugs through repository issues without uploading private client material unnecessarily.
