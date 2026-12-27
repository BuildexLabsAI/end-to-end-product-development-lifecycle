# 01 · DISCOVER

"01 · DISCOVER – Ideointi ja ongelman ymmärtäminen"

Stages of this module, word for word from the stage table:

| # | Vaihe | Mitä tehdään | Päärooli |
|---|---|---|---|
| 1 | Ideation & Brainstorming | Jalostetaan alkuperäistä ideaa | Product Manager |
| 2 | Product Discovery | Selvitetään käyttäjät, ongelma ja tarpeet | Product Manager |

Role in both stages: Product Manager – "Mitä rakennetaan?"

The work comes here from three places: a new idea, the back-loop "Idea vaatii muutoksia" from 02 · VALIDATE, and the back-loop "Käyttäjäpalaute" from the working product. It goes on to 02 · VALIDATE.

The product's tech stack is chosen in stage 11. "Tech stack on seuraus tuotteen vaatimuksista." Suggest no technology in this module. A technology may be named only as the founder's own constraint.

## Methodology

### Stage 1 · Ideation & Brainstorming

Task: "Jalostetaan alkuperäistä ideaa". The raw idea becomes a clear idea that the founder stands behind.

**Ask the founder** (skip what the founder already told you):

1. Tell the idea the way you would tell it to a friend. What happens when someone uses it?
2. Where did the idea come from? What did you see or live through?
3. Who do you see using it first?
4. What do those people do today instead?
5. What would make you say after a year that this worked?
6. What must the product never become?
7. What do you already have: customers, contacts, data, money, time, rules you must follow?

**Work out:**

1. The idea in one sentence, in the founder's own words.
2. Other versions of the idea. Bring them yourself: a narrower one, a wider one, one for a different user, one that solves the same problem in a different way. Say what each would win and lose.
3. The version the founder wants to take further, and why.
4. The assumptions the idea rests on. Mark each one as known or as believed. The source describes analysing the evidence to tell apart what is true about a service and what is assumed (source: [Defra, Working in the alpha phase][defra]).

**How to brainstorm:** build on the founder's words first, then add your own ideas, then challenge. A challenge comes with a reason from research or from logic.

### Stage 2 · Product Discovery

Task: "Selvitetään käyttäjät, ongelma ja tarpeet".

Discovery is about understanding the users and what they try to get done, the limits that bind the product, and a shared view of the goal (source: [G-Cloud 14 service definition, page 4][gc14]). It covers the research of user needs, the business goals, the constraints and the ideas that will be tested next (source: [G-Cloud 15 service definition, page 25][gc15]).

**Ask the founder:**

1. Who exactly has the problem? Describe one real person or company you know.
2. What are they trying to get done? What goes wrong today?
3. How often does it happen? What does it cost them in time, money or trouble?
4. How do they get by now? What have they already tried?
5. Is the user the same person as the one who pays and the one who decides?
6. Which of these things do you know from your own experience, and which do you believe?
7. What should the product bring to you and your company?
8. What limits are there: money, time, law, contracts, systems that already exist?

**Ask also for the early look** (technical risks, security and cost are assessed already in discovery):

1. Does the product handle personal data, money, health data or data about children?
2. Does the idea depend on something that may not be possible, for example data from another company, or a machine being right every time?
3. How much can it cost per month to keep the product running?

**Work out:**

1. The user groups and a short profile of each core user.
2. The problem in one statement: who has it, what goes wrong, how often, what it costs.
3. The user needs. For each need: who has it and what the evidence is.
4. The business goals of the founder.
5. The constraints: technical, legal, commercial.
6. How success will be measured. The measures named at the end of discovery are used later to explain the decision to go on (source: [GOV.UK, How the alpha phase works][govuk]).
7. The riskiest assumptions. These are the ideas to test in 02 · VALIDATE.
8. The early look: a first assessment of the technical risks, the security and privacy questions, and the cost. The full work comes in stages 9, 14 and 15.

## Research process

Run the agents as SKILL.md section 8 says.

### Stage 1 · Ideation & Brainstorming

| Research agent | Finds out |
|---|---|
| Idea background agent | What already exists in the spirit of this idea: products, earlier tries, tries that failed and why. A first sweep. The full study is stage 3. |
| Problem signs agent | Where people talk about the problem behind the idea, and in what words. |

Use the results to bring better versions of the idea to the brainstorm.

**Handoff to stage 2:**

1. The idea in one sentence.
2. The versions that were looked at and the one that was chosen, with the reason.
3. The list of assumptions, each marked known or believed.
4. What the first sweep found, with sources.
5. Questions for stage 2: who the users are, what the problem is, what they need.

### Stage 2 · Product Discovery

| Research agent | Finds out |
|---|---|
| Users and needs agent | Who has the problem, how they describe it in their own words, what they do today, what they need. Uses public discussions, reviews and studies. |
| Constraints agent | Which laws, rules and standards bind a product of this kind and these users. Which technical or commercial limits are known. |
| Early look agent | The first assessment of technical risks, security and cost: is some part hard or not yet proven, what kind of data is handled, what products of this kind cost to run. |

Compare the research with what the founder said. Where they differ, show both to the founder.

**Handoff to 02 · VALIDATE:**

1. `PRODUCT_VISION.md` in its started form.
2. The user groups, the problem statement and the needs, each with its evidence.
3. The constraints and the success measures.
4. The riskiest assumptions, in order of risk.
5. The early look at technical risks, security and cost.
6. Questions for stage 3: how big the market is and which solutions exist already.

## Document templates

| Document | Template | What this module writes |
|---|---|---|
| `PRODUCT_VISION.md` | `templates/PRODUCT_VISION.md` | Stage 1: "Idea in one sentence", "Assumptions". Stage 2: "Purpose", "Problem", "Users and their needs", "Goals and success measures", "Constraints". The headings "Vision" and "Competitive advantage" wait for stage 5. |
| `TECHNICAL_FEASIBILITY.md` | `templates/TECHNICAL_FEASIBILITY.md` | Stage 2: only the heading "Early look from discovery". |
| `SECURITY.md` | `templates/SECURITY.md` | Stage 2: only the heading "Early look from discovery". |
| `COST_ESTIMATION.md` | `templates/COST_ESTIMATION.md` | Stage 2: only the heading "Early look from discovery". |

Under the headings that wait for a later stage, write one line that names the stage that fills them.

## Quality criteria

### Stage 1 · Ideation & Brainstorming

Good enough to move on when:

1. The idea is said in one sentence and the founder agrees with it.
2. More than one version of the idea was looked at, and the choice has a reason.
3. The assumptions are listed, each marked known or believed.
4. You brought ideas and challenges of your own. The result is not only the founder's first words written down.
5. No technology is suggested.

Not good enough: go on with the brainstorm.

### Stage 2 · Product Discovery

Good enough to move on when:

1. Each user group is described, and the description has a source: the founder's own experience or a research link.
2. The problem statement says who, what, how often and at what cost.
3. Each need has evidence. A need without evidence is written as an assumption.
4. The constraints and the business goals are written down.
5. The success measures are named.
6. The early look at technical risks, security and cost is written.
7. The riskiest assumptions are listed in order, ready for testing.

Must go back to stage 1 when discovery shows that the real problem is different from the one the idea assumed. Then refine the idea again with what was learned.

[defra]: https://digital.defra.gov.uk/content/working-in-alpha
[govuk]: https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works
[gc14]: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/700364/527904981750870-service-definition-document-2024-04-26-1313.pdf
[gc15]: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92782/656463818172413-service-definition-document-2026-01-29-1634.pdf
