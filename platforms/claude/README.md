# Use Caribbean AI Framework in Claude

1. Keep the complete `caribbean-ai-alignment/` folder beside this guide.
2. From this repository's root, run `python3 tools/package_skill.py claude` to create an upload ZIP in `dist/`.
3. In Claude, open **Customize → Skills**, choose **+ Create skill → Upload a skill**, and upload that ZIP. Enable the skill.
4. Start a task using the prompt in this repository's README. Provide the evidence you want reviewed.

Code execution and file creation must be enabled. Team and Enterprise administrators may control availability. If a script cannot run in your account, use its local Python command and supply the resulting JSON; do not claim an execution that did not occur.

The package preserves the same core method with Claude instructions. Installation does not grant additional access to private systems.

Source, checked 3 December 2026: [Claude's official skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
