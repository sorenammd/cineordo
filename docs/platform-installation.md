# Install Film Studio Kit on Claude, Antigravity or ChatGPT/Codex

All packages are English and use the open Agent Skills format. The self-contained
`film-director` skill includes the other 15 production roles as local references,
assets, schema and validator. This avoids relying on cross-skill file access in
hosted products. The modular source remains in `skills/` for advanced local use.
Choose **one** installation method for a given project; duplicate skill names can
cause confusing discovery. Read the contents of any skill before enabling it.

## Claude (web / desktop chat)

Download `film-director-claude-chatgpt-v0.2.0.zip` from Releases. In Claude,
enable code execution and file creation if necessary; use Customize > Skills
(or the current Plugins & Skills area) > create/upload skill. Upload the ZIP
as one skill. Then ask: “Use film-director. Interview me as the screenwriter
first. Do not generate video yet.” If your organization disables uploads,
use the fallback below. See [Claude help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Claude Code

From a clone of this repository, run the local installer against an existing
project (no global settings changed unless you explicitly choose global):

```sh
python3 scripts/install_skill.py claude-code --project /path/to/project --dry-run
python3 scripts/install_skill.py claude-code --project /path/to/project
```

Alternatively extract `film-studio-kit-claude-code-v0.2.0.zip` into a project
after checking that `.claude/skills/film-director` does not exist. Start a new
session and invoke `/film-director`. The installer refuses to overwrite
existing skills. For personal scope add `--global` (writes to ~/.claude/skills).
See [Claude Code documentation](https://code.claude.com/docs/en/skills).

## Google Antigravity and Codex

Both discover project skills in `.agents/skills/`. Choose your own project:

```sh
python3 scripts/install_skill.py antigravity --project /path/to/project
# or:
python3 scripts/install_skill.py codex --project /path/to/project
```

Alternatively extract `film-studio-kit-antigravity-codex-v0.2.0.zip` into the
project if the destination skill does not exist. For a global skill, use
`--global` (writes to ~/.agents/skills). Antigravity: invoke `/film-director`;
Codex: invoke `$film-director` or explicitly request the skill in plain language.
Restart or refresh skill discovery if needed. See [Antigravity agent skills](https://antigravity.google/docs/skills/)
and [OpenAI Codex workflow examples](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex).

## ChatGPT

For personal Skills uploads, use Plugins > Skills > Add > Upload from your
computer, and select `film-director-claude-chatgpt-v0.2.0.zip`. Where personal
plugin ZIP import is enabled, you can instead choose Plugins > Add ZIP file
and use `film-studio-kit-chatgpt-plugin-v0.2.0.zip`. Do not install both if they
would expose the same skill. Availability and scanning depend on your account.
The plugin uses a portable root manifest, one self-contained skill and no
MCP service, authentication, hooks, external uploads or automatic generation.
These are GitHub downloads, not an approved public listing in the ChatGPT
Plugin Directory. See [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
and [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins).

## Manual chat fallback

If native installation is unavailable, extract the standalone ZIP, attach
its SKILL.md, intake questionnaire and supporting Markdown files as needed,
and paste the invocation above. The agent must explicitly report any
unavailable tools and keep the handoff in draft until verified.
Do not paste private project or character files into a service without
permission. No paid generation or publication is triggered by this kit.

## Build your own packages

```sh
python3 scripts/package_platforms.py --out dist
python3 -m unittest discover -s tests -v
```

The ZIPs are built by a local Python script; only standard library modules
are required. The self-contained roles keep all references under the
skill root. The installer does not contact any service or change credentials.
Platform layout is verified against vendor documentation as of 2026-12-25;
hosted installation/invocation is subject to account availability and has
not been live-installed during packaging.
