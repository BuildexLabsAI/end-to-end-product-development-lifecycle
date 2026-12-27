# 05 · PLAN

"05 · PLAN – Kustannukset ja toteutussuunnitelma"

Stages of this module, word for word from the stage table:

| # | Vaihe | Mitä tehdään | Päärooli |
|---|---|---|---|
| 15 | Cost Estimation | Arvioidaan rakentamisen ja ylläpidon kustannukset | CTO |
| 16 | Implementation Planning | Pilkotaan tuote konkreettisiksi kehitystehtäviksi | Tech Lead |

Roles: stage 15, CTO – "Miten tämä kannattaa teknisesti toteuttaa?" Stage 16, Tech Lead – "Missä järjestyksessä se rakennetaan?"

The work comes here from 04 · DESIGN. It goes on to 06 · BUILD & LAUNCH.

## Methodology

### Stage 15 · Cost Estimation

Task: "Arvioidaan rakentamisen ja ylläpidon kustannukset". The document holds "Kustannukset eri käyttäjämäärillä".

Start from the early look in `COST_ESTIMATION.md`.

**Ask the founder:**

1. How many users do you expect at the launch, after a year, and if things go very well?
2. How much money is there for building, and how much per month for running?
3. Who builds the product: a development team, a coding agent, or both?

**Work out:**

1. The user numbers to count with. Take them from `BUSINESS_MODEL.md` and the founder's answers. Use more than one level.
2. The cost of building: the work, and the tools needed for the work.
3. The cost of running, for each service in `TECH_STACK.md` and `INFRASTRUCTURE.md`, at each user number.
4. How much one user uses, for example requests, stored data, calls to AI services and payments. Write these as assumptions with their source.
5. The cost of one user compared with the income from one user in `BUSINESS_MODEL.md`.
6. The largest costs, and the points where a price jumps because a limit is passed.
7. Ways to lower the cost, and what each would change.

Tell the founder the result in plain words: what it costs to build, what it costs per month at each level, and whether the business model carries it.

If the cost does not fit, say which earlier decision causes it. Reopen that document: the tech stack with a new ADR, the scope in `MVP_SCOPE.md`, or the price in `BUSINESS_MODEL.md`.

### Stage 16 · Implementation Planning

Task: "Pilkotaan tuote konkreettisiksi kehitystehtäviksi".

The plan turns the documents into steps that can be given to someone, finished and measured (source: [AWS, What is SDLC?][aws]).

**Ask the founder:**

1. Is there a date for the first version?
2. What do you want to see working first?
3. How do you want to follow the work?

**Work out:**

1. The order of building. The base comes first, for example the project, the environments, the publishing, the data model, and the sign-in if the product has one. Then the features of the first version, ordered by what depends on what, and after them the features of the "later" list.
2. Where the risky parts come in the order, and the reason.
3. The steps of the plan, and what works and can be shown after each.
4. The tasks. Each task is small enough to be given to one developer or one coding agent. Each task says what to do, which documents to read, what it depends on, when it is done, and how it is tested.
5. The testing strategy: what is tested, at which level, by a machine or by hand. Many teams test the code as soon as they write it, so testing often runs beside development (source: [AWS][aws]). It holds the tests of each user story's acceptance criteria and the security tests from `SECURITY.md`.
6. The roadmap: the first version, then the "later" list of `MVP_SCOPE.md` in order, and what is to be learned before each step.
7. The instructions for coding AI agents: what the product is, in which order to read the documents, the stack, the commands, the rules of the code, and how a task is taken and finished.

Every task must trace back to a user story or to a named technical reason, and every user story must have its tasks. The tasks of the first version are marked.

## Research process

Run the agents as SKILL.md section 8 says.

### Stage 15 · Cost Estimation

| Research agent | Finds out |
|---|---|
| Price agent | The current list price of every service in the stack, from the vendor's own price page, with the date and the limits of each price level. |
| Usage agent | How much one user of a product of this kind uses: requests, storage, AI calls. From published figures of comparable products. |
| Build cost agent | What building a product of this size costs with the chosen way of building. |

**Handoff to stage 16:**

1. `COST_ESTIMATION.md` with the costs at each user number.
2. The largest costs and the price jumps.
3. Any earlier decision that was reopened because of cost, with its new ADR.
4. The budget and the dates that the plan must fit.

### Stage 16 · Implementation Planning

| Research agent | Finds out |
|---|---|
| Build order agent | The documented way to set up and structure a project with the chosen stack, and the known traps in the order of building. |
| Testing agent | The testing approach and tools that fit the chosen stack and the kinds of tests the product needs. |

**Handoff to 06 · BUILD & LAUNCH:**

1. All 22 documents, linked to each other.
2. `AGENTS.md` as the first document to read.
3. `TASKS.md` with the first task to start from.
4. The assumptions that are still untested and the open questions, each with the name of who answers it and with the build decision that rests on it, if there is one.

Open the handoff message with two things, before any details. First, the one-page overview in its last form, as SKILL.md section 8 defines it. Then say as CTO, in plain words, whether this plan leads to a finished product, and name the gaps.

This handoff is the end result that can be given to a development team or to a coding agent. The readiness rule of SKILL.md section 8 decides whether it may be called technically validated and implementation-ready. If it may not, mark the handoff provisional at its top and name each decision that waits.

## Document templates

| Document | Template | Stage |
|---|---|---|
| `COST_ESTIMATION.md` | `templates/COST_ESTIMATION.md` | 15 (started in stage 2) |
| `TESTING_STRATEGY.md` | `templates/TESTING_STRATEGY.md` | 16 |
| `ROADMAP.md` | `templates/ROADMAP.md` | 16 |
| `IMPLEMENTATION_PLAN.md` | `templates/IMPLEMENTATION_PLAN.md` | 16 |
| `TASKS.md` | `templates/TASKS.md` | 16 |
| `AGENTS.md` | `templates/AGENTS.md` | 16 |

Links: each task in `TASKS.md` links to the user story, the screen, the endpoint and the table it touches. `IMPLEMENTATION_PLAN.md` links to the tasks of each step. `AGENTS.md` links to every other document in reading order.

Before the handoff, go through all 22 documents once. Fix every link that leads nowhere and every place where two documents say different things.

## Quality criteria

### Stage 15 · Cost Estimation

Good enough to move on when:

1. The cost of building and the cost of running are both given.
2. The cost of running is counted at more than one user number.
3. Every price has a source and a date.
4. The assumptions about use are written down with their sources.
5. The cost of one user is compared with the income from one user.
6. The founder has heard the result in plain words.

Not good enough: the cost does not fit the business model and no earlier decision has been reopened. Reopen it first.

### Stage 16 · Implementation Planning

Good enough to move on when:

1. Every user story has tasks, with those of the first version marked, and every task has a user story or a named technical reason.
2. Every task says what to do, what to read, what it depends on, when it is done and how it is tested.
3. The order has no task before the task it depends on.
4. The plan says where the risky parts come in the order, and why.
5. The testing strategy covers the acceptance criteria of every user story and the security tests.
6. A coding agent that reads only `AGENTS.md` and the documents it links to can start the first task without asking.
7. All links between the documents work, and the documents do not contradict each other.
8. The founder says that the one-page overview (SKILL.md section 8) makes clear what is built, in which order, who does it, and what the founder's own next step is. The work of this stage is not done before that.
9. The handoff says whether the package is ready by the readiness rule of SKILL.md section 8. If it is not, the handoff and `AGENTS.md` are marked provisional and name each decision that waits.

Not good enough: fix the documents. If a gap is in the design, reopen the document of 04 · DESIGN that owns it.

[aws]: https://aws.amazon.com/what-is/sdlc/
