# end-to-end-product-development-lifecycle

An agent skill, Idea-to-Product, that takes a founder from a raw idea to ready-to-build product documents.

## Commands

- Install: nothing to install. Python 3 runs the test.
- Run: tell a coding agent to read `src/idea-to-product/SKILL.md`, then tell it an idea
- Test: `python3 tests/test_skill_files.py`
- Sanity check: the same test (seconds, no network)

## Project conventions

- The skill is `src/idea-to-product/`. It must work alone when only that folder is copied or linked.
- `src/idea-to-product/templates/AGENTS.md` is a template for the founder's project. It holds no instructions for this repository.
- **Keep the names.** The names of the stages, phases, roles and documents come from the specification of the skill. Do not
  rename or translate them. Finnish items stay Finnish and English items stay English.
- **Change a rule in every place.** The same matter can be in `SKILL.md`, in more than one module and in a template. Search for
  it in the whole skill folder before you change it.
- The product as a whole is specified and designed. `MVP_SCOPE.md` decides only what is built first.
- The text of the repository names no agent tool. Write "agent skill" or "coding agent".

<!-- buildexlabs-standard:start (copy of src/agents-block.md in BuildexLabsAI/.github; edit it there, not here) -->
## BuildexLabsAI repository standard

Every repository in the BuildexLabsAI organization follows these rules. The full version, with
the reasons, is CONTRIBUTING.md in the BuildexLabsAI/.github repository.

- **Layout.** The top level holds README.md, AGENTS.md, CLAUDE.md, DECISIONS.md, .gitignore,
  src/, tests/, docs/, scripts/, tool config files, and folders a tool requires at the root
  (such as public/ or supabase/). All code lives in src/. Inside src/ the framework's own
  convention wins: src/app/ for Next.js, src/<package>/ for Python.
- **Names.** Lowercase kebab-case (`athlete-model.md`) for the repository, the top level and
  everything in docs/. Everywhere: no spaces, no non-ASCII characters, and no two names that
  differ only by letter case. Inside src/, tests/ and scripts/, follow the language's own
  convention (`snake_case.py`, `Button.tsx`).
- **Never commit** secrets (.env files, keys, tokens). Media, documents and large files may go
  into git; GitHub itself refuses any file over 100 MiB. Small assets the app ships (icons,
  fonts, wasm) belong in src/ or public/.
- **Exceptions** go in `.github/standard-exceptions`, one path per line with its reason:
  `prisma  # Prisma reads its schema from a folder at the root`.
- **Branches.** Never commit to main directly. Name branches `feat/…`, `fix/…`, `docs/…`,
  `chore/…`, `refactor/…` or `test/…`. Agent tools' own prefixes (`claude/…`, `codex/…`) are
  accepted.
- **Commits and pull request titles** follow Conventional Commits:
  `feat(api): add athlete height endpoint`. Pull requests are squash-merged, so the title
  becomes the commit on main.
- **Decisions** that the code and git log cannot show go in DECISIONS.md, one dated line each.
- **README.md** is written with the readme-generator skill: its sections for the project type,
  plus the template's Run it locally, Deploy, Media and large files, First-time setup and Owner.
  Then the simple-english skill makes one Simplified Technical English (STE) pass over all prose,
  in its default mode. Run every command before it goes in and keep only the ones that work.
  Codex reviews it at high reasoning effort before it reaches main.
- **Check before you push:** `bash .github/scripts/check-standard.sh`. CI runs the same check
  on every pull request.
<!-- buildexlabs-standard:end -->
