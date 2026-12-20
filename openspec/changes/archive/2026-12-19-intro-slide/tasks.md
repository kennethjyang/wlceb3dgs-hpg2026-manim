# Tasks

## 1. Repository assets and ignore rules

- [x] 1.1 Copy the HPG, University of Washington, Inria, and Université Côte d’Azur logo images from the source ODP into descriptive PNG files under `assets/`; verify that all four files exist and are readable images.
- [x] 1.2 Add `media/` and `slides/files/` to `.gitignore`; verify with `git check-ignore` that representative intro intermediate and slide-file paths are ignored.

## 2. Intro scene

- [x] 2.1 Implement the `intro` scene with the source title, authors, affiliations, four repo-local logos, second-slide three-line text, and Monokai Pro Light theme; verify that the scene module passes Ruff and Pyrefly.
- [x] 2.2 Add the built-in wipe transition and second-slide `2` indicator while leaving the title unnumbered; verify a 1080p render visually shows the wipe, no title number, and second-slide number `2`.
- [x] 2.3 Render the intro with its isolated `media/intro` folder; verify that `slides/intro.json` and `slides/files/intro/` are generated and that both slides use the copied repository assets.

## 3. Task workflow and integration

- [x] 3.1 Add `Taskfile.yml` with a source-sensitive intro build using `-q h` and `media/intro`, followed by a default always-run non-fullscreen presentation command; verify with `uv run task --list` and inspection of the resulting task commands.
- [x] 3.2 Verify incremental behavior with consecutive default-task invocations: an unchanged source must reuse the build while still opening the player, and a source change must rebuild the intro before playback.
- [x] 3.3 Verify build isolation and repository independence: confirm intro outputs stay under `media/intro` and `slides/files/intro`, no scene or task references the sibling directory, and generated paths remain ignored; run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pyrefly check`.

## 4. Revision: theme and title layout

- [x] 4.1 Switch the theme to `GitHub Light Default` and verify both slides render with the new palette; verify the scene passes Ruff and Pyrefly.
- [x] 4.2 Center the title, authors, and affiliations and move them down above the logo row as in the reference slides; verify a 1080p render visually matches the reference layout.
- [x] 4.3 Re-run integration checks: Taskfile incremental behavior, `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyrefly check`, and ignore rules.

## 5. Revision: black-on-white theme

- [x] 5.1 Replace the GitHub Light Default theme with Karma Light HC (white background, black foreground); verify both slides render black-on-white at 1080p, Ruff and Pyrefly pass, and the integration checks (incremental build, ignore rules) still hold.

## 6. Revision: typography and typst dependency

- [x] 6.1 Center the title lines, bold only the first author’s name on the title slide, and apply the source emphasis on the second slide (regular, bold, italic); verify both 1080p slides render correctly and Ruff/Pyrefly pass.
- [x] 6.2 Record the `typst` dependency addition in the planning artifacts and confirm the render pipeline still uses built-in Manim `Text` objects.
