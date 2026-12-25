# Install CineOrdo

CineOrdo is a zero-dependency Agent Skills project: one entry skill with 15
specialist role references and 16 modular source skills. Node.js 18+ is
needed only for the optional CLI and its verifier. No Python, API key,
background service, postinstall script, or video-generation permission is
required for normal skill installation or use.

## One-command skill installation (Skills.sh)

```sh
npx skills add sorenammd/cineordo --skill film-director
```

Select your supported agent in the interactive installer. This installs the
self-contained skill, not just a single Markdown file. Use the skill name
explicitly in chat; do not generate video until the writer approves.
[Skills.sh CLI documentation](https://www.skills.sh/docs/cli).

## Node.js installer without any third-party dependency

The package is published on the [npm Registry](https://www.npmjs.com/package/cineordo). Install directly with npm or npx:

```sh
npx cineordo install codex
npx cineordo install antigravity
npx cineordo install claude-code
```

For a pinned, independently downloadable artifact, the GitHub release tarball also works:

```sh
npx --yes --package=https://github.com/sorenammd/cineordo/releases/download/v0.4.0/cineordo-0.4.0.tgz cineordo install codex
npx --yes --package=https://github.com/sorenammd/cineordo/releases/download/v0.4.0/cineordo-0.4.0.tgz cineordo install antigravity
npx --yes --package=https://github.com/sorenammd/cineordo/releases/download/v0.4.0/cineordo-0.4.0.tgz cineordo install claude-code
```

Append `--project /path/to/project`, `--global` for deliberate personal
installation, or `--dry-run` to preview. The installer refuses overwrite
and symlink destinations. Alternatively, install the package into a project
using `npm install --save-dev <tarball-url>`, then run `npx cineordo install codex`.
Pin the package version when a reproducible installation is required.
Use `npx cineordo validate path/to/manifest.json` after installation.
The verifier checks bundled structural rules and semantic consistency, not arbitrary JSON Schema.

## Native Claude Code plugin

```sh
claude plugin marketplace add sorenammd/cineordo
claude plugin install cineordo@cineordo-marketplace
```

In Claude Code chat, invoke `/cineordo:film-director`. The plugin can
also be installed from an approved custom marketplace. No official Anthropic
Marketplace listing is claimed. [Install Claude plugins](https://code.claude.com/docs/en/plugins/install).
For Claude chat, upload `cineordo-film-director-claude-chatgpt-v0.4.0.zip` via
Customize/Skills or Plugins & Skills, depending on your account.
[Claude Skills help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Native Google Antigravity plugin

```sh
agy plugin install https://github.com/sorenammd/cineordo
```

Or import `cineordo-antigravity-plugin-v0.4.0.zip` if your client
supports local plugin bundles. Otherwise unpack it and use `agy plugin install ./cineordo`
with the actual extracted directory. Invoke `/film-director`.
The GitHub repository contains the native manifest, icon and skills.
The Google Marketplace partner catalog is a separate approval process.
[Antigravity plugin documentation](https://antigravity.google/docs/build-plugins/).

## ChatGPT and Codex

Download `cineordo-chatgpt-plugin-v0.4.0.zip` and in ChatGPT web,
use Plugins > Add ZIP file wherever private plugin import is available.
Alternatively upload the standalone `cineordo-film-director-claude-chatgpt-v0.4.0.zip`
in Plugins > Skills > Add > Upload from your computer.
Codex also supports the CLI or the Skills.sh method above. Account access,
scanning and organization policy can affect imports. This is a
skills-only distributable plugin, not an approved directory listing.
[OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
and [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

See the [migration guide](migration.md) if upgrading a prior installation.

## Manual fallback and validation

Extract the standalone archive if native import isn't available. Attach the
main SKILL.md plus the local reference files needed for the selected task,
or put them in a workspace accessible to the agent. In chat say, “Use
film-director. Interview me as the screenwriter first. Do not generate video yet.”
If no shell or Node.js is available, record the checks as unrun.
Validation checks format and consistency, not artistic quality, rights
clearance or authorization to generate video.

```sh
npm test
node skills/film-director/scripts/validate-manifest.mjs examples/coffee-mystery/manifest.json
```

The Python validator remains optional for full JSON Schema checking; no
Python is needed for the Node installer, semantic checks, or native plugin.

## Rebuilding archives locally
Run `python3 scripts/package_platforms.py --out /path/to/new-output-directory` from a checkout. This builds seven archives, including standalone native Claude Code and Antigravity plugin bundles. Existing versioned archives are refused. This does not replace existing public downloads, publish a release, or establish vendor approval.
Skills.sh is a separate third-party installer with its own dependencies, network use and telemetry; the zero-dependency claim applies to this repository's Node CLI. Review its source and select an explicit version for reproducible use. Local source and packed-package testing do not prove the current public registry artifact is identical to a review branch.
