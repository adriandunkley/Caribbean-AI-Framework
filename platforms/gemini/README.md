# Use Caribbean AI Framework in Gemini

1. Keep the complete `caribbean-ai-alignment/` folder beside this guide.
2. Open **Customize → Skills → Create → Upload** in Gemini.
3. Upload the complete folder or a ZIP with `SKILL.md` and its reference files. You can create the ZIP with `python3 tools/package_skill.py gemini` from this repository's root.
4. Review the imported instructions, select **Create**, and name the skill in your next task.

Use the complete package so the referenced evidence, templates and any local script remain available. Gemini's supported features depend on the account and current interface. These scripts do not need internet access. If execution is unavailable, run the Python command locally and provide its result.

Source, checked 3 December 2026: [Google's official skills guide](https://support.google.com/gemini/answer/17094296). This package targets Skills; older Gemini Gems are not the required installation route.
