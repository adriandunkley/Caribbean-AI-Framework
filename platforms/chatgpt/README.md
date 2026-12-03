# Use Caribbean AI Framework in ChatGPT

Where Skills is available, open **Plugins → Skills → Add → Upload from your computer** and use the complete `caribbean-ai-alignment/` folder. `python3 tools/package_skill.py chatgpt` creates an upload archive in `dist/`. Follow any account-specific scan or review shown by ChatGPT.

For a Project fallback, create a Project, add `instructions.md` and the reference files, and tell ChatGPT to follow those instructions for the task. Keep the supporting files available; a pasted short prompt alone omits the detailed method. Python calculations require an available execution tool or a local run.

Only supplied context and authorised available connectors are in scope. A skill cannot automatically read your entire conversation history.

Official sources, checked 3 December 2026: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt). Availability depends on the product and workspace.
