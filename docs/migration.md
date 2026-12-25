# Migrating to CineOrdo

CineOrdo is the continuation of Film Studio Kit under a new name. Version 0.4.0 includes the independent hardening audit and updates the package identity, CLI, plugins and release archive names.

| Surface | Current identifier |
|---|---|
| GitHub | [sorenammd/cineordo](https://github.com/sorenammd/cineordo) |
| npm / CLI | [cineordo](https://www.npmjs.com/package/cineordo) |
| Skills.sh | `npx skills add sorenammd/cineordo --skill film-director` |
| Claude Code marketplace | `cineordo-marketplace` |
| Native plugin ID | `cineordo` |
| Entry skill | `film-director` (unchanged) |

Install the new CLI with `npx cineordo install codex`, or choose your target in the [platform installation guide](platform-installation.md). The existing installer deliberately refuses to overwrite a skill directory: back up and review your customized skill before replacing it. The functional entry skill and manifest version remain stable; the manifest JSON Schema identifier now uses the CineOrdo namespace. The audit strengthened validation, so review previously accepted malformed manifests.

The old npm package `film-studio-kit@0.3.0` and historical v0.3.0 archives retain their original names and content. They are not the current release. GitHub redirects the former repository URL; update Git remotes, bookmarks, pinned dependency URLs, and plugin registrations to the new identity. For Claude Code, remove or disable the obsolete plugin registration after checking your local configuration, then add the CineOrdo marketplace and install the new plugin. Do not install duplicate skills into the same active project.

No existing local installations, project data, or historical release artifacts are automatically deleted or overwritten.
