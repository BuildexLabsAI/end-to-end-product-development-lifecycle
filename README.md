# End-to-End Product Development Lifecycle

An agent skill, Idea-to-Product, that takes a founder with no technical background from a raw idea to ready-to-build product
documents. A development team or a coding agent builds from them.

## Install

In the second line, write the path of the skills folder of your coding agent. Then run the three lines:

```bash
git clone https://github.com/BuildexLabsAI/end-to-end-product-development-lifecycle
SKILLS_FOLDER="$HOME/path/to/your/agent/skills"
ln -s "$PWD/end-to-end-product-development-lifecycle/src/idea-to-product" "$SKILLS_FOLDER/idea-to-product"
```

If your agent has no skills folder, give it the full path of this file in the clone, and tell the agent to read it:
`end-to-end-product-development-lifecycle/src/idea-to-product/SKILL.md`.

## Usage

Open an empty folder for the project and tell your coding agent the idea in your own words:

```
I have an idea for a product: a platform where companies find business partners with the aid of AI.
Turn my idea into a product.
What tech stack do I need for this?
```

The first reply shows all the work from the idea to a finished product on one page. Stage 1 starts in the same reply.

To continue later, open the same folder and ask the agent to continue the project. The skill reads the documents, names what is
missing, and goes on from the first unfinished stage.

## What it does

The skill leads the founder through 20 stages in six main phases. It speaks the language of the founder.

```mermaid
flowchart TD
    A["01 DISCOVER<br/>Stages 1-2: idea, users, problem"]
    B["02 VALIDATE<br/>Stages 3-4: market research, tests of assumptions"]
    C["03 DEFINE<br/>Stages 5-7: strategy, requirements, MVP scope"]
    D["04 DESIGN<br/>Stages 8-14: UX, architecture, tech stack, security"]
    E["05 PLAN<br/>Stages 15-16: costs, implementation plan"]
    F["06 BUILD & LAUNCH<br/>Stages 17-20: build, test, launch, monitor"]
    G["Working product"]
    A -- riskiest assumptions --> B
    B -- decision to go on --> C
    C -- requirements --> D
    D -- technical design --> E
    E -- tasks --> F
    F --> G
    B -- the idea must change --> A
    D -- technical limits --> C
    G -- user feedback --> A
```

- **Overview.** A one-page overview opens every handoff between stages. It shows what is known, where it is written, and what
  is missing.
- **Roles.** The skill changes its role with the stage: Product Manager, Product Strategist, Product Designer, CTO, Solution
  Architect, Security Architect, Tech Lead and others.
- **Research.** Each stage names its research tasks and the question of each one. A claim without a source stays marked as an
  assumption.
- **Recommendations.** The skill compares alternatives, recommends one, and explains technical words in plain language.
- **Readiness.** Every handoff is marked as provisional while a build decision waits for an unverified point.

The result is 22 linked documents in Markdown. One of them, `ADR/`, is a folder with one file for each significant technical
decision. Each document has a template in the skill. The table shows the phase that writes most of each document. Other phases
start some of them earlier or update them later.

| Phase | Documents |
|---|---|
| 01 DISCOVER | `PRODUCT_VISION.md` (finished in 03 DEFINE) |
| 02 VALIDATE | `MARKET_RESEARCH.md` |
| 03 DEFINE | `BUSINESS_MODEL.md`, `PRD.md`, `USER_STORIES.md`, `MVP_SCOPE.md` |
| 04 DESIGN | `USER_FLOWS.md`, `UX_UI_SPEC.md`, `TECHNICAL_FEASIBILITY.md`, `ARCHITECTURE.md`, `TECH_STACK.md`, `DATABASE_SCHEMA.md`, `API_SPEC.md`, `INFRASTRUCTURE.md`, `SECURITY.md`, `ADR/` |
| 05 PLAN | `COST_ESTIMATION.md`, `TESTING_STRATEGY.md`, `ROADMAP.md`, `IMPLEMENTATION_PLAN.md`, `TASKS.md`, `AGENTS.md` |

## What it does not do

- It does not choose the tech stack when it hears the idea. Stage 11 chooses it from the requirements and constraints.
- It does not replace tests with real users. The skill plans these tests and helps the founder to run them.
- It does not promise that the idea is good. If the tests speak against the idea, the skill says so.
- It does not build the product on its own. Stages 17 to 20 tell a team or a coding agent how to build from the documents.
- It is not all in English. Some tables and quoted lines are in Finnish, the language in which the skill was specified.

**Status:** Only the start of stage 1 has a trial run, with one example idea. No project has gone through all 20 stages yet.

## Requirements

- A coding agent that can read and write files.
- Web search in that agent, for the research.
- Optional: an agent that can start other agents. Then the research tasks of a stage run at the same time.

## Run it locally

There is nothing to build. This test examines the structure of the skill:

```bash
python3 tests/test_skill_files.py
```

The test makes sure that:

- each of the 20 stages is in one module, with its method, research tasks, handoff and quality criteria
- each of the 22 documents has a template with headings, and the loading table of `SKILL.md` names existing templates
- each path that starts with `modules/` or `templates/` leads to a file

The test does not run the skill and does not judge what the text says.

## Deploy

Not deployed.

## Media and large files

None.

## First-time setup

Once per clone, switch on the check that runs before every commit:

```bash
git config core.hooksPath .github/hooks
```

## Owner

@eskokoivula

## License

MIT. The method cites pages of AWS, GOV.UK, Defra, Microsoft, Atlassian and two G-Cloud suppliers. The links are at the end of
`src/idea-to-product/SKILL.md`.
