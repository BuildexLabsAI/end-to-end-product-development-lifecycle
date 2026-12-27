# 03 · DEFINE

"03 · DEFINE – PRD, ominaisuudet ja MVP"

Stages of this module, word for word from the stage table:

| # | Vaihe | Mitä tehdään | Päärooli |
|---|---|---|---|
| 5 | Product Strategy | Määritellään visio, kilpailuetu ja liiketoimintamalli | CPO |
| 6 | Product Requirements | Määritellään tuotteen ominaisuudet ja toiminta | Product Manager |
| 7 | MVP Scoping | Päätetään ensimmäisen version sisältö | PM + CTO |

Roles: stage 5, CPO. Stage 6, Product Manager – "Mitä rakennetaan?" Stage 7, PM + CTO – "Mitä rakennetaan?" and "Miten tämä kannattaa teknisesti toteuttaa?"

The work comes here from 02 · VALIDATE, or from 04 · DESIGN through the back-loop "Tekniset rajoitteet". It goes on to 04 · DESIGN.

The product's tech stack is chosen in stage 11. Choose and recommend no technology in this module. A technology may be named only as the founder's own constraint. In stage 7 the CTO speaks about effort and risk, not about tools.

## Methodology

### Stage 5 · Product Strategy

Task: "Määritellään visio, kilpailuetu ja liiketoimintamalli".

**Ask the founder:**

1. Where should the product be in a few years, if all goes well?
2. Why are you the right person or company to build it?
3. Who pays for it, and for what exactly?
4. How do the customers find the product and start to use it?
5. What must the product earn for the work to make sense to you?

**Work out:**

1. The vision: what the world looks like for the users when the product works. One short paragraph.
2. The competitive advantage: what this product does that the existing solutions do not, and why they cannot copy it easily. It must rest on the gap in `MARKET_RESEARCH.md`.
3. The business model: who pays, for what, how the price is formed, at what level compared with the existing solutions, and how customers are reached.
4. Other business models that were looked at, and why they lost.
5. The assumptions in the business model. They join the list of assumptions.

Propose the model yourself, from the research. Then challenge it with the founder.

### Stage 6 · Product Requirements

Task: "Määritellään tuotteen ominaisuudet ja toiminta".

"PRD on tässä keskeinen dokumentti. Se määrittelee tuotteen tarkoituksen, ominaisuudet, käyttäjätarpeet ja toiminnallisuuden."

The PRD is written the way the cited source describes (source: [Atlassian, product requirements][atlassian]):

1. It holds the goals, the background, the assumptions, the user stories, the design, the open questions and what is not done.
2. It is short. It links to the other documents and does not repeat them.
3. It is kept up to date. A PRD that is written once and then left alone goes stale.
4. It keeps to the higher-level requirements and leaves the details of implementation out.

The same source warns against specifying a whole project in great detail before any engineering work begins. This process does specify the whole before the main build. That is a deliberate tension with the source's warning: the founder's package can be handed over only when the whole is specified first. Prototypes and the PoC before the build, and the updates of the documents during the build, make the problem smaller. They do not remove it.

**Ask the founder:**

1. What must a user be able to do with the product? Go through one whole use from start to end.
2. What happens before the user comes to the product, and what happens after?
3. Are there different kinds of users who may do different things?
4. What must the product never let happen?
5. How many users do you expect at the start and after a year?

**Work out:**

1. The features. Each feature answers a user need from `PRODUCT_VISION.md`. A feature without a need is marked as an assumption.
2. The behaviour of each feature: what the user does, what the product does, what happens when something goes wrong.
3. The user stories with acceptance criteria. A story says who wants what and why. The criteria say how to see that it works.
4. The hidden requirements. The founder seldom says these, and the product still needs them. Go through at least: signing up and signing in, user roles, payments, messages to the user, tools for the founder to manage the product, the user's right to see and remove their data, languages, accessibility, terms and privacy texts, support, and what happens to old data.
5. The requirements for quality, in numbers where possible: how many users, how fast, how often it may be down, how sensitive the data is. They are put in order and used to choose the architecture style later (source: [Microsoft Learn, Architecture styles][msstyles]).
6. The questions that are still open, and who answers each.
7. What the product does not do.

### Stage 7 · MVP Scoping

Task: "Päätetään ensimmäisen version sisältö". The Product Manager and the CTO decide together.

**Ask the founder:**

1. Which one thing must work on the first day?
2. What could be done by hand at first, without building it?
3. Is there a date or a budget that the first version must fit?
4. Who are the first users, by name or by kind?

**Work out:**

1. The goal of the first version: what it must prove or bring.
2. For each feature of the PRD, three things: how much it matters to the first users, how much work it is, and how risky it is. The CTO gives the last two in plain words.
3. Three lists: in the first version, later, not doing. The lists decide what is built first, not what is specified: the later stages specify and design the whole product that `PRD.md` defines, the "later" list included.
4. The check of the whole: how the first users get from the start to the end of their problem with the first version, counting what is done by hand at first. The source works towards solving a whole problem for users, and calls getting the scope right probably the most important part of making it simple to use (source: [GOV.UK, How the alpha phase works][govuk]).
5. Which assumptions the first version still tests, and how success is measured.

Unnecessary complexity and overengineering are to be avoided.

When the work comes back from 04 · DESIGN with "Tekniset rajoitteet", change the PRD and the scope here. Tell the founder what the constraint is, what it changes, and what you recommend.

## Research process

Run the agents as SKILL.md section 8 says.

### Stage 5 · Product Strategy

| Research agent | Finds out |
|---|---|
| Business model agent | How products of this kind earn money, at what price levels, and which models have worked or failed. |
| Competitive advantage agent | Which advantages last in this market and which are copied fast. What the existing solutions would have to change to close the gap. |

**Handoff to stage 6:**

1. `PRODUCT_VISION.md` finished and `BUSINESS_MODEL.md` written.
2. The vision, the competitive advantage and the business model in a few lines.
3. What the business model demands from the product, for example payments or different customer levels.
4. Questions for stage 6: which features the strategy needs.

### Stage 6 · Product Requirements

| Research agent | Finds out |
|---|---|
| Hidden requirements agent | What a product of this kind must have because of law, rules, standards and what users expect: for example data protection rights, accessibility and payment rules. |
| Feature reference agent | Which features users of the existing solutions use most, and which missing features they complain about. |

**Handoff to stage 7:**

1. `PRD.md` and `USER_STORIES.md`.
2. The features with the need behind each.
3. The hidden requirements that were found, with sources.
4. The requirements for quality in numbers.
5. Questions for stage 7: what the first version can leave out.

### Stage 7 · MVP Scoping

| Research agent | Finds out |
|---|---|
| First version reference agent | What the first versions of products of this kind held, and what they left for later. |
| Effort and risk agent | For each kind of feature in the PRD: how hard it is known to be, and whether it exists as a ready-made service. No tool is chosen yet. |

**Handoff to 04 · DESIGN:**

1. `MVP_SCOPE.md` with the three lists.
2. The user stories, with those of the first version marked.
3. The features that the CTO marked as risky or heavy.
4. The requirements for quality from the PRD.
5. Questions for 04 · DESIGN: how the product is used, whether it can be built, and what it is made of.

## Document templates

| Document | Template | Stage |
|---|---|---|
| `PRODUCT_VISION.md` | `templates/PRODUCT_VISION.md` | 5: fill "Vision" and "Competitive advantage". The document is finished here. |
| `BUSINESS_MODEL.md` | `templates/BUSINESS_MODEL.md` | 5 |
| `PRD.md` | `templates/PRD.md` | 6 |
| `USER_STORIES.md` | `templates/USER_STORIES.md` | 6 |
| `MVP_SCOPE.md` | `templates/MVP_SCOPE.md` | 7 |

Links: `PRD.md` links to `PRODUCT_VISION.md`, `MARKET_RESEARCH.md`, `BUSINESS_MODEL.md` and `USER_STORIES.md`. `MVP_SCOPE.md` links to the features of `PRD.md` and the stories of `USER_STORIES.md` by their numbers.

## Quality criteria

### Stage 5 · Product Strategy

Good enough to move on when:

1. The vision is one short paragraph that the founder agrees with.
2. The competitive advantage names the gap in `MARKET_RESEARCH.md` that it rests on.
3. The business model says who pays, for what, and at what price level, and the price level has a source.
4. At least one other business model was compared.
5. The assumptions of the business model are written down.

Not good enough: do the missing research or comparison.

### Stage 6 · Product Requirements

Good enough to move on when:

1. Each feature points to a user need.
2. Each user story has acceptance criteria that can be checked.
3. The hidden requirements have been gone through, and each one is in the PRD or is marked as not needed with a reason.
4. The requirements for quality are in numbers where a number is possible.
5. The open questions and the things not done are listed.
6. A developer who was not in the conversation can tell from the PRD what the product is for and what it must do.
7. No technology is chosen or recommended.

Not good enough: fill the gaps with the founder.

### Stage 7 · MVP Scoping

Good enough to move on when:

1. Every feature of the PRD is in one of the three lists.
2. It is written how the first users get from the start to the end of their problem with the first version, counting what is done by hand at first.
3. Each feature in the first version has a reason to be there.
4. The CTO's view of work and risk is written for each feature in the first version.
5. The measures of success for the first version are named.
6. The founder has agreed to the scope.

Must come back here from 04 · DESIGN ("Tekniset rajoitteet") when the design shows that a requirement cannot be built as written, or only at a cost that the business model cannot carry.

[atlassian]: https://www.atlassian.com/agile/product-management/requirements
[govuk]: https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works
[msstyles]: https://learn.microsoft.com/azure/architecture/guide/architecture-styles/
