# AGENTS.md

Rules and principles for agents working on **this** project.

---

## 1. Core Rules

### 1.0 Document Conventions

When updating this document, append new information or sections. Do NOT delete or overwrite existing content unless explicitly directed. Always ask before making structural changes. When in doubt, keep it.

### 1.1 Forbidden Patterns

The following are **strictly prohibited**:

- Hardcoded secrets, API keys, or credentials.
- `print()` statements in production code (use `logging` instead).
- `except Exception:` bare exception handling.
- `eval()`, `exec()`, `__import__()` at any level.
- Comments of any kind: `#` comments, docstrings, and triple-quoted string literals used as documentation (including module, class, function, and attribute docstrings) in code files. Do not create, add, or preserve any of them; code must be self-explanatory through names and structure.
- Mutating a list while iterating over it.
- Blocking I/O (`requests`, synchronous HTTP clients) inside async functions.

### 1.2 Security Rules

Follow the [OWASP Top 10](https://owasp.org/www-project-top-10/) for every piece of code written:

- Never store plaintext secrets. Use `os.environ` / `pydantic-settings` when configuration is needed.
- Validate and sanitize user input with Pydantic models when an external interface is introduced.
- File uploads must pass whitelist + MIME validation.
- All configuration defaults must be production-safe. No `DEBUG=true` in non-local configs.
- Implement secure token verification if authentication is added. Reject tokens with weak algorithms.
- Log at structured JSON level and strip PII before logging when logging is introduced.
- Validate all outbound tool URLs against an allowlist. Disallow `file://`, `gopher://`, `dict://` schemes.

### 1.3 Git Operations

- **Never rebase under any circumstance without explicit agreement from the user.** Never assume your decision is correct.
- **Never amend a commit.** Use additional commits instead.
- Never force push.
- **Skill execution is implied authorization.** When a skill is executing — standalone or as part of a chained workflow — the skill's own directives constitute the user's authorization for the git operations it performs (staging, committing, pushing, and opening a PR on the branch it created). Do not halt to request explicit agreement for these. The prohibitions above (rebase, amend, force-push) still apply and are never implied by skill execution.

### 1.4 Core Principles

- **DRY**: Extract repeated logic into functions, classes, or utilities. Reuse scene helpers and configuration rather than duplicating code. No copy-paste code blocks greater than three lines.
- **KISS**: Prefer simple, readable code over clever solutions. If a solution requires more than three levels of indentation or a helper function with more than 10 lines, reconsider it.
- **YAGNI**: Do NOT build features, abstractions, or configurations not required by the current presentation. No generic "future-proof" wrappers. Ad-hoc solutions are acceptable as long as they serve a present requirement.
- **No Unneeded Refactoring**: Do not refactor working code for style, naming, or structure unless it directly addresses a bug, improves performance, or is required by the current presentation. Refactoring without a clear purpose wastes time and introduces risk.
- **Single Responsibility**: Each module, class, and function must have one reason to change.
- **Open/Closed**: Extend via composition — not by modifying existing logic.
- **Dependency Inversion**: Depend on abstractions (protocols / ABCs) for external services. Inject implementations when external services are introduced.

---

## 2. Project Context

This is a **Manim Community Edition (ManimCE) presentation project**. It uses `manim` and `manim-slides` to build and present animated slides.

### 2.0 Expected Project Layout

```
pyproject.toml                 # uv project, dependencies, and development tools
uv.lock                        # locked dependency graph
src/
  wlceb3dgs_hpg2026_manim/
    __init__.py                # package entry point
README.md                      # project documentation
```

Scene and presentation modules should live under `src/wlceb3dgs_hpg2026_manim/` unless the project structure indicates otherwise.

### 2.1 Quick Commands

| Command | Purpose |
| --- | --- |
| `uv sync` | Install or synchronize the project environment |
| `uv run task --list` | List tasks provided by go-tasks |
| `uv run task <name>` | Run a named go-task task |
| `uv run ruff check .` | Lint the Python project |
| `uv run ruff format .` | Format the Python project |
| `uv run pyrefly check` | Run Pyrefly type checking |
| `uv run manim-slides render <file> <SceneName>` | Render a slide |

### 2.2 Assets

For development the sibling directory `~/Documents/WLCEB3DGS Paper Assets` contains the original source presentation we are rebuilding.

### 2.3 Design rules

- Put slide numbers in the bottom right.
- Use the shared reference palette (`src/wlceb3dgs_hpg2026_manim/reference_colors.py`), extracted from the reference presentation, instead of scene-local colors.

---

## 3. Python Conventions

### 3.1 Language & Tooling

- **Python**: 3.14+ (`from __future__ import annotations`)
- **Package manager**: `uv` — the **only** supported package manager. Never use `pip`.
- **Type checking**: `pyrefly`
- **Formatting and linting**: `ruff` (line-length 88)
- **Testing**: unit tests are intentionally not required for this presentation project
- **Git hooks**: no test, coverage, or formatting hook is required

### 3.2 Style

- Use 4 spaces for indentation. No tabs. Maximum line length: 88 characters.
- Follow [PEP 8](https://peps.python.org/pep-0008/) and [PEP 484](https://peps.python.org/pep-0484/).
- All public functions and classes MUST have type hints. Do not write docstrings or any comments.
- Private functions prefixed with `_`.
- Functions: `snake_case`. Constants: `UPPER_SNAKE_CASE`.

### 3.3 Error Handling

- Raise typed exceptions. Define domain-specific exceptions in `<project>/errors.py` when a presentation needs them.
- Catch at the boundary, not inside logic, when an error must be translated or reported.
- Never swallow exceptions silently.

### 3.4 Async

ManimCE scene rendering is synchronous by default. If async code is introduced, use `async def` and `await` consistently and never mix blocking I/O in async contexts.

### 3.5 Testing

- Do not add or run unit tests unless the user explicitly requests them.
- Do not add coverage requirements or coverage hooks.
- Validate scene changes with Ruff and Pyrefly, and render the affected scene for visual verification when possible.

---

## 4. Framework Conventions

### 4.1 ManimCE

- Build scenes with Manim Community Edition APIs.
- Keep scene code in the `src/wlceb3dgs_hpg2026_manim/` package.
- Use clear scene and animation names; avoid unnecessary abstraction.

### 4.2 Presentation Slides

- Use `manim-slides` for slide-based presentation behavior when needed.
- Preserve the intended slide order and timing.
- Render and inspect the presentation after changing scene behavior.

### 4.3 Theming

- Take every scene color from the shared reference palette (`reference_colors.py`); no hex literals in scene modules and no theme plugin.
- Set scene backgrounds explicitly from the palette.
- Keep presentation-wide colors, fonts, and layout consistent.

---

## 5. Git Conventions

### 5.1 Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add ManimCE presentation scene
fix: correct slide transition timing
docs: update AGENTS.md with project conventions
chore: update ManimCE dependencies with uv
```

### 5.2 Branching

- Main branch is `main`.
- Feature branches: `feat/<short-desc>` or `fix/<short-desc>`.
- Do not commit directly to `main`. Use a feature branch for changes.
- Do not commit, push, or open a PR unless the user requests it.

### 5.2.1 Agent Workflow

When making a non-trivial code or documentation change, use a feature branch and keep the change focused. Follow the user's explicit instructions for committing and publishing; never rebase, amend, or force push.

### 5.3 Code Review

- All non-trivial changes require review when requested.
- Ruff and Pyrefly checks are mandatory for Python changes; unit tests are not required.
- PR descriptions, when requested, must reference related presentation requirements or design documents.

### 5.4 Pull Request Templates

If a `.github/PULL_REQUEST_TEMPLATE.md` file exists, it MUST be used when creating PRs. Fill out every section — do not leave any section blank. If a section does not apply, write `N/A` rather than skipping it.

---

## 6. Operational Rules

### 6.1 Validation

Run the narrowest relevant checks:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyrefly check
```

Do not run unit tests or coverage commands unless explicitly requested.

### 6.2 Task Runner

Tasks are handled with **go-tasks** (`go-task-bin`). Invoke them through `uv run task`; use existing task definitions instead of ad hoc task scripts.

### 6.3 Pre-commit Hook

No pre-commit hook is required for this project. Do not add a hook that runs tests, enforces coverage, or regenerates coverage artifacts.

### 6.4 Configuration

`pyproject.toml` and `uv.lock` are the source of truth for Python dependencies and development tools. Use `uv` for dependency changes; do not introduce a separate package manager.

### 6.5 Rendering

Use the ManimCE CLI through `uv run manim` to render changed scenes. Visual verification is required for presentation changes when a render can be produced.

### 6.6 Unreachable Code

Code that can never execute is a smell. Remove dead code to avoid confusion and unnecessary complexity.

### 6.7 Parallel builds (Taskfile)

- **Use Taskfile aggregators for full builds; never hand-roll a sequential render loop.** `default` and `html` declare `parallel: true` on their `deps`, so all seven `*-build` tasks run concurrently and the aggregator's own command (`present` / `convert`) waits until every dep finishes.
- **Parallelism is safe only because builds are isolated.** Each `*-build` writes its own `--media_dir media/<scene>`, its own `slides/<scene>.json` manifest, and its own `slides/files/<scene>/` output, and declares `sources` / `generates` / `status` so unchanged scenes are skipped incrementally. Never add a parallel dep that shares a `--media_dir`, manifest, or output directory with another, and never render two scenes into the same `media_dir` from separate shells.
- **Shared sources are read-only, not shared state.** `toc.py` feeds two builds and `throughput-build` lists `blend.py` as a source; that is safe in parallel because builds only read sources. A new dep relationship on a shared *output* requires serializing those tasks (drop `parallel: true` or split the dep chain), not hoping for luck.
- **Agent development loop:** for a single-scene change, run only `uv run task <scene>-build` (e.g. `uv run task blend-build`); for a full-deck check, run `uv run task html` (or `uv run task default`) and let `parallel: true` do the fan-out. Do not invoke `uv run manim-slides render` directly for a full build, and do not serialize per-scene renders one after another when the aggregator already parallelizes them.
- **Independent checks may run concurrently** with a build (e.g. `uv run ruff check .` and `uv run pyrefly check` alongside `uv run task <scene>-build`) only because they write no scene outputs; keep the render itself the only writer of `media/`, `slides/`, and `out/`.

---

## 7. Session Learnings

Discovery notes about the codebase.

### 7.1 README is the source of truth for project layout

The `README.md` may show a more up-to-date presentation structure. When in doubt, use it to verify the layout in section 2.0. Use `pyproject.toml` for the authoritative dependency and tooling configuration.

### 7.2 Parallel builds were already structurally safe

The aggregators listed all `*-build` deps but ran them serially (no `parallel: true`). Each build's per-scene `--media_dir` and manifest made the deps independent, so enabling `parallel: true` on `default` and `html` changed scheduling only — no build logic, paths, or ordering of `present` / `convert` arguments.

---

## 8. Checklist Before Marking a TODO Complete

- [ ] No comments or docstrings in code files.
- [ ] Unit tests are not required; do not add or run them unless requested.
- [ ] `ruff check` and `ruff format --check` pass through `uv`.
- [ ] `pyrefly` reports zero errors on changed files.
- [ ] No hardcoded secrets or credentials introduced.
- [ ] Dependency changes use `uv` only.
- [ ] Tasks are run with `uv run task` when a go-task definition applies.
- [ ] Changed ManimCE scenes are rendered and visually checked when possible.
- [ ] Full builds go through `uv run task html` / `uv run task default` (parallel deps), not a sequential per-scene render loop; single-scene changes use `uv run task <scene>-build`.

## 9. No Comments

Code files MUST contain no comments and no docstrings. This includes `#` comments, module/class/function docstrings, attribute docstrings, and any other documentation string. Write code that is self-explanatory through clear names and structure. Documentation belongs in `README.md` and `AGENTS.md` only, never in source code.
