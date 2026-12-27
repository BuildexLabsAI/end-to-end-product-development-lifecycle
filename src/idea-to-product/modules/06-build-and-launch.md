# 06 · BUILD & LAUNCH

"06 · BUILD & LAUNCH – Kehitys, testaus ja julkaisu"

Stages of this module, word for word from the stage table:

| # | Vaihe | Mitä tehdään | Päärooli |
|---|---|---|---|
| 17 | Development | Rakennetaan tuote | Developers |
| 18 | Testing & QA | Testataan toimivuus ja laatu | QA Engineer |
| 19 | Deployment & Launch | Viedään tuote tuotantoon | DevOps + PM |
| 20 | Monitoring & Iteration | Seurataan käyttöä ja kehitetään tuotetta | Product + Engineering |

Role with a question: stage 17, Senior Developer – "Miten se toteutetaan käytännössä?" Stages 18, 19 and 20 are led by the roles the table names.

The work comes here from 05 · PLAN. It ends in "Toimiva tuote". From there the back-loop "Käyttäjäpalaute" leads to 01 · DISCOVER.

The product is built from the documents by a development team or by a coding agent. Who builds is written in `IMPLEMENTATION_PLAN.md` under "Who builds". Build it yourself only when that is you. This module says how the documents are used in the build and how they are kept true while it goes on.

## Methodology

Stages 17 to 19 are run for one version at a time. The tasks, user stories, flows, tests (the security tests too) and infrastructure named in them mean those that the version being built needs. The rest is done with its own version.

### Stage 17 · Development

Task: "Rakennetaan tuote".

**How the build runs:**

1. The builder reads `AGENTS.md` first, then the documents it links to.
2. The tasks of the version that is being built are taken from `TASKS.md` in the order of `IMPLEMENTATION_PLAN.md`.
3. Each task is built in small steps. Many teams test the code as soon as they write it, so testing often runs beside development (source: [AWS, What is SDLC?][aws]).
4. A task is done when its "done when" line in `TASKS.md` holds and its tests pass.
5. When the build shows that a document is wrong, fix the document. When the project and its environments have been set up, check the commands marked as planned in `AGENTS.md` and correct them. When a significant technical decision changes, write a new ADR that replaces the old one, and bring the list of decisions in `ARCHITECTURE.md` up to date.
6. Security is part of every stage of the work (source: [AWS][aws]). So the rules of `SECURITY.md` hold in every task.

**Ask the founder** only questions about the product that the documents leave open. Show working pieces often, in plain words: what works now, what comes next.

**Work out:** for each task, how it is done in practice with the chosen stack. That is the Senior Developer's question.

### Stage 18 · Testing & QA

Task: "Testataan toimivuus ja laatu".

**How the testing runs:**

1. Follow `TESTING_STRATEGY.md`.
2. Use tests run by a machine and tests done by hand together (source: [AWS][aws]).
3. Check the acceptance criteria of every user story in the version that is being built.
4. Walk through every flow of the version that is being built in `USER_FLOWS.md`, also the paths where something goes wrong. Check the words on the screens against `UX_UI_SPEC.md`.
5. Run the security tests of `SECURITY.md` and check accessibility.
6. Each fault is fixed, or written down with a decision on when it is fixed.

Testing does not have to wait for the end of development. It often runs beside it (source: [AWS][aws]).

**Ask the founder** to use the product as a first user would, and to say where it does not do what they expected.

### Stage 19 · Deployment & Launch

Task: "Viedään tuote tuotantoon".

**How the launch runs:**

1. Set up production as `INFRASTRUCTURE.md` says: the environment, its settings, the packaging and the install (source: [AWS][aws]).
2. Test the way back before the launch: how a bad release is taken out. If this product does not need one, write the reason.
3. When it fits the product, open it in steps: first to a limited number of users, to collect feedback and improve, then to everyone, once the product is seen to hold (sources: [G-Cloud 14 service definition, page 4][gc14]; [G-Cloud 15 service definition, page 25][gc15]).
4. The Product Manager's side, for the things that are in the product's scope: the terms and privacy texts are in place, payments work with real money, support is reachable. The measures of success are being collected.

**Ask the founder:**

1. Does the product open to a small group first? If so, who are they?
2. On which day does the product open, and who tells the users?

### Stage 20 · Monitoring & Iteration

Task: "Seurataan käyttöä ja kehitetään tuotetta".

**How the following runs:**

1. Watch how the product works, how safe it is and how users get on with it. Fix faults and answer users' problems (source: [AWS][aws]).
2. Measure the product against the success measures that were set in the earlier stages (source: [G-Cloud 15 service definition, page 25][gc15]).
3. Collect what users say and do.
4. Compare the real use and the real cost with `BUSINESS_MODEL.md` and `COST_ESTIMATION.md`.
5. Take the feedback back to the start: "Käyttäjäpalaute" leads to 01 · DISCOVER. There it is handled like a new idea: what is the problem, who has it, what do they need.
6. The next version in `ROADMAP.md` comes back through stages 17 to 19 for its own release: its tasks, its user stories and flows, its launch.

**Ask the founder:**

1. What do users tell you directly?
2. What surprised you after the launch?

## Research process

Run the agents as SKILL.md section 8 says.

### Stage 17 · Development

| Research agent | Finds out |
|---|---|
| Implementation agent | When a task meets something the documents do not answer: the documented way to do it with the chosen technology, in its current version. |

**Handoff to stage 18:** what was built, task by task; which documents were changed in the build and why; the new ADRs; the parts the builders are least sure about.

### Stage 18 · Testing & QA

| Research agent | Finds out |
|---|---|
| Failure agent | The known ways in which products of this kind and the chosen technologies fail, so that those are tested. |

**Handoff to stage 19:** the test results against `TESTING_STRATEGY.md`; the faults that are still open and the decision on each; whether the product meets the release rule of `TESTING_STRATEGY.md`.

### Stage 19 · Deployment & Launch

| Research agent | Finds out |
|---|---|
| Launch requirements agent | What the launch needs from outside: the rules of the place where the product is published, and the notices the law asks for in the launch countries. |

**Handoff to stage 20:** what is in production; who the first users are; what is being measured and where it can be seen; the way back if something breaks.

### Stage 20 · Monitoring & Iteration

| Research agent | Finds out |
|---|---|
| Usage agent | What the product's own data shows: use, faults, cost, the measures of success. |
| Feedback agent | What users say about the product, to the founder and in public. |
| Market watch agent | What has changed in the market and among the existing solutions since `MARKET_RESEARCH.md` was written. |

**Handoff to 01 · DISCOVER ("Käyttäjäpalaute"):**

1. What users do and say, with the source of each finding.
2. How the product stands against its measures of success.
3. Which assumptions the real use confirmed and which it broke.
4. The ideas for change, as raw ideas for stage 1.

## Document templates

This module writes no new document, apart from new records in `ADR/`. It keeps the 22 documents true.

| Document | What this module does to it |
|---|---|
| `TASKS.md` | Stage 17: the state of each task. New tasks when the build finds them. |
| `ADR/` | Stages 17 to 20: a new record for each significant technical decision, when it is made or changed. Template: `templates/ADR/ADR-TEMPLATE.md`. |
| `TESTING_STRATEGY.md` | Stage 18: changed when testing shows a gap in it. |
| `INFRASTRUCTURE.md` | Stage 19: changed when the real production differs from the plan. |
| `ROADMAP.md` | Stage 20: the next steps after the launch. |
| `COST_ESTIMATION.md` | Stage 20: the real costs beside the estimates. |
| Any other document | Fixed in the same stage in which it is found to be wrong. |

Load the template of a document only when a whole section must be rewritten.

## Quality criteria

### Stage 17 · Development

Good enough to move on when:

1. Every task of the version that is being built is done by its own "done when" line.
2. The tests of each task pass.
3. The documents match what was built.
4. Every significant technical decision made in the build has an ADR.

Not good enough: finish the open tasks, or fix the documents that no longer match.

### Stage 18 · Testing & QA

Good enough to move on when:

1. The acceptance criteria of every user story in the version that is being built are tested.
2. Every flow of the version that is being built was walked through, also the error paths. The flows of later versions are tested with their own release.
3. The security tests that this version needs are done.
4. Every fault is fixed or has a written decision.
5. The release rule of `TESTING_STRATEGY.md` is met.

Must go back to stage 17 when a fault must be fixed before the launch.

### Stage 19 · Deployment & Launch

Good enough to move on when:

1. This version runs in production as `INFRASTRUCTURE.md` says, with the infrastructure that it needs.
2. The way back was tested, or the reason why this product does not need it is written.
3. If the product was opened in steps, the feedback of the first group was handled before it opened to everyone.
4. The measures of success are being collected.
5. The Product Manager's side of the launch is in place, for the things that are in the product's scope.

Must go back to stage 18 or 17 when users find faults that stop them from using the product.

### Stage 20 · Monitoring & Iteration

Good enough when:

1. The product is measured against the success measures set earlier.
2. Faults and users' problems are followed and handled.
3. The feedback is written down with its sources.

Must go back to 01 · DISCOVER ("Käyttäjäpalaute") when the feedback or the use shows a need for change.

[aws]: https://aws.amazon.com/what-is/sdlc/
[gc14]: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/700364/527904981750870-service-definition-document-2024-04-26-1313.pdf
[gc15]: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92782/656463818172413-service-definition-document-2026-01-29-1634.pdf
