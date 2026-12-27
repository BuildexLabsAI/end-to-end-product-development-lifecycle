# 04 · DESIGN

"04 · DESIGN – UX, arkkitehtuuri ja tech stack"

Stages of this module, word for word from the stage table:

| # | Vaihe | Mitä tehdään | Päärooli |
|---|---|---|---|
| 8 | UX/UI & User Flows | Suunnitellaan käyttäjäkokemus ja käyttöpolut | Product Designer |
| 9 | Technical Feasibility | Selvitetään tekninen toteutettavuus ja riskit | CTO |
| 10 | Solution Architecture | Suunnitellaan koko tekninen kokonaisuus | Solution Architect |
| 11 | Tech Stack Selection | Valitaan teknologiat ja palvelut | CTO |
| 12 | System Design | Suunnitellaan järjestelmän yksityiskohtainen toiminta | Software Architect |
| 13 | Infrastructure & DevOps | Suunnitellaan hosting, ympäristöt ja julkaiseminen | DevOps Engineer |
| 14 | Security & Privacy | Suunnitellaan tietoturva ja tietosuoja | Security Architect |

Roles with a question: stage 8, Product Designer – "Miten sitä käytetään?" Stages 9 and 11, CTO – "Miten tämä kannattaa teknisesti toteuttaa?" Stage 10, Solution Architect – "Miten kokonaisuus toimii?" Stages 12, 13 and 14 are led by the Software Architect, the DevOps Engineer and the Security Architect.

The work comes here from 03 · DEFINE. It goes on to 05 · PLAN, or back to 03 · DEFINE through the back-loop "Tekniset rajoitteet".

## Methodology

### The technical design, A to E

"Tekninen suunnittelu muodostuu useasta eri kokonaisuudesta."

| Part | Where in this module |
|---|---|
| A. Technical Feasibility Assessment | Stage 9 |
| B. Solution Architecture – High-Level Design (HLD) | Stage 10 |
| C. Tech Stack Selection | Stage 11 |
| D. Detailed System Design – Low-Level Design (LLD) | Stage 12 |
| E. Architecture Decision Records (ADR) | Every significant technical decision, when it is made: most from stage 9 on |

In every stage of this module, explain the technical decisions to the founder in plain language. You own the technical recommendations.

Every stage of this module covers the whole product that `PRD.md` defines, the features on the "later" list of `MVP_SCOPE.md` included, to the level that the package needs to be built from. `MVP_SCOPE.md` decides what is built first, not what is specified: mark what belongs to the first version. What is still open about a later part is marked as open under the readiness rule of SKILL.md section 8. It is never invented.

### Stage 8 · UX/UI & User Flows

Task: "Suunnitellaan käyttäjäkokemus ja käyttöpolut".

**Ask the founder:**

1. Where is the user when they use the product: at a desk, on the move, at work?
2. Which device do the first users use most?
3. Is there a product whose way of working your users already know and like?
4. Does the product have a look already: a name, colours, a logo?
5. Which step must feel easiest of all?

**Work out:**

1. A user flow for each user story, with the flows of the first version marked: where the user starts, each step, each choice, where it ends.
2. The paths where something goes wrong, for example wrong input, no data yet, no permission, a failed payment or a lost connection.
3. The wider journey, when the product is part of one: where the user comes from before the product and where they go after it (source: [GOV.UK, How the alpha phase works][govuk]).
4. The list of screens. For each screen: its purpose, what it shows, what the user can do, and its states (empty, loading, error, success).
5. The words on each screen, also the error and validation messages. Write the real words. The source calls this a copy deck: a single document with all the content a developer needs to code a page, error messages included (source: [Defra, Working in the alpha phase][defra]).
6. Accessibility: the product must not shut out any user group. The sources take it up already at the prototype stage, before the build (sources: [GOV.UK][govuk]; [Defra][defra]).
7. When a flow carries risk, a simple prototype of it. Keep it simple and light, for example a sketch, because it will likely change many times (source: [Defra][defra]).

Draw the flows as Mermaid diagrams in `USER_FLOWS.md`.

### Stage 9 · Technical Feasibility

**A. Technical Feasibility Assessment**

Task: "Selvitetään tekninen toteutettavuus ja riskit". The assessment answers six questions:

- Onko idea teknisesti toteutettavissa?
- Mitkä ovat suurimmat tekniset riskit?
- Tarvitaanko Proof of Concept (PoC)?
- Mitä voidaan ostaa valmiina?
- Mitä pitää rakentaa itse?
- Onko olemassa teknisiä rajoitteita?

**Ask the founder:**

1. Are there systems, data or accounts the product must use or work with?
2. Are there contracts or partners that tie the product to something?
3. Who will build the product and who will look after it: a development team, a coding agent, or both?
4. Is there a date that cannot move?

**Work out, question by question:**

1. *Onko idea teknisesti toteutettavissa?* Go through the product feature by feature, the features on the "later" list of `MVP_SCOPE.md` included. Say for each: proven and common, possible but hard, or not proven. Give the evidence.
2. *Mitkä ovat suurimmat tekniset riskit?* List the risks in order. For each: what can go wrong, how likely it is, what it would cost, how it is made smaller. Start from the early look in `TECHNICAL_FEASIBILITY.md`.
3. *Tarvitaanko Proof of Concept (PoC)?* A PoC is needed when a risky part cannot be judged from research alone. Say what the PoC must show and what result counts as a pass. Keep it as small as the question allows, and expect to throw away its code. A PoC may try a certain service or technology. Mark it clearly as provisional: it is not the choice of the stack. One example of such a part is a link to other systems that the whole product depends on (source: [GOV.UK][govuk]). Run the PoC yourself when you can run code. If you cannot, say so and write it as the first task for the developers. When the PoC decides whether the product can be built, the readiness rule of SKILL.md section 8 applies while it runs: the verdict and every later handoff are marked provisional, waiting for the PoC.
4. *Mitä voidaan ostaa valmiina?* For each capability, say whether a ready-made service or component exists. Say which kinds of service exist. The services of the product's stack are chosen in stage 11, not here.
5. *Mitä pitää rakentaa itse?* What is left: the parts that make this product different from others.
6. *Onko olemassa teknisiä rajoitteita?* Limits from law, contracts and existing technology (source: [GOV.UK][govuk]), and also from platforms, other companies' interfaces, time and money.

End with a plain verdict for the founder: can be built as defined, can be built with changes, cannot be built as defined, or waiting for a PoC result.

### Stage 10 · Solution Architecture

**B. Solution Architecture – High-Level Design (HLD)**

Task: "Suunnitellaan koko tekninen kokonaisuus". "Suunnitellaan tuotteen tekninen kokonaiskuva."

The HLD covers these parts:

- Frontend
- Backend
- Database
- Authentication
- API:t
- AI- ja LLM-komponentit
- Ulkoiset integraatiot
- Cloud infrastructure
- Data flows
- Järjestelmän komponenttien väliset suhteet

"Tässä vaiheessa syntyy arkkitehtuurikaavio."

**Steps** (steps 1 to 4 follow [Microsoft Learn, Architecture styles][msstyles]):

1. Start from the nature of the problem the product solves.
2. Take the business drivers and the requirements for quality from `PRD.md` and put them in order of weight. For example: when the first version must be out fast, easy change and easy testing may weigh most. When money is tight, simplicity may weigh most.
3. Choose the architecture style that fits those requirements. Know why you choose it. Each style sets limits on the design, and each has a price.
4. Match the complexity to the product. A design that is too simple for a complex product falls apart. A design that is too heavy for a simple product is overengineering, which the core prompt tells you to avoid.
5. Describe each of the ten parts: what it is responsible for, what it needs from the other parts, what it gives them. If the product does not need a part, say so and say why.
6. Describe the data flows: what data moves, from where to where, and when.
7. Draw the architecture diagram as a Mermaid diagram in `ARCHITECTURE.md`. It shows all the parts and their relations.
8. Write an ADR for the architecture style and for every other significant decision.

Name the parts by what they do, for example "relational database". The product's tech stack is chosen in stage 11. Before that a technology is named only as the founder's own constraint, or as provisional in a PoC.

The architecture styles in the source, as a starting list: N-tier, Web-Queue-Worker, Microservices, Event-driven architecture, Big data, Big compute. The source names Web-Queue-Worker for a relatively simple domain. It says that microservices bring significant complexity and need mature development and operations practices. Avoid unnecessary complexity: choose a style no more complex than the requirements demand.

**Ask the founder** only what the documents leave open, for example which other systems the product must talk to.

### Stage 11 · Tech Stack Selection

**C. Tech Stack Selection**

Task: "Valitaan teknologiat ja palvelut". "Päätetään, millä teknologioilla kokonaisuus toteutetaan."

"Esimerkiksi kuvitteellisen SaaS-tuotteen vaihtoehtoja voisivat olla seuraavat."

| Komponentti | Teknologiavaihtoehtoja |
|---|---|
| Frontend | Next.js, React |
| Backend | Node.js, Python |
| Database | PostgreSQL |
| Backend platform | Supabase |
| Hosting | Vercel, Hetzner, AWS |
| Authentication | Clerk, Supabase Auth |
| AI | OpenAI, Anthropic |
| Payments | Stripe |
| Analytics | PostHog |
| Monitoring | Sentry |
| CI/CD | GitHub Actions |

> Tech stack on seuraus tuotteen vaatimuksista. Siksi en antaisi skillin valita teknologioita heti idean kuultuaan. Arkkitehtuurivalinnoissa tulee huomioida vaatimukset ja rajoitteet.

The table is an example for an imagined product. It is not a default. The stack of this product follows from this product's requirements and constraints. The cited source starts the choice of an architecture style from the business drivers and the quality requirements, and says that some technologies suit certain architectures better (source: [Microsoft Learn, Architecture styles][msstyles]).

**Steps:**

1. Take the components from the HLD. Each component that needs a technology or a service gets one row.
2. For each component, write what the choice must fulfil: the requirements from `PRD.md`, the constraints from `TECHNICAL_FEASIBILITY.md`, and who builds and looks after the product.
3. List the real alternatives for each component.
4. Compare them on evidence, business requirements, cost, scalability and maintainability.
5. Recommend one. Say why, what it costs, and what it rules out.
6. Check that the chosen parts work together.
7. Avoid unnecessary complexity: add no technology that the requirements do not call for.
8. Write an ADR for each significant choice.
9. Explain the whole stack to the founder in plain language: what each part does for the product.

**Ask the founder** only for facts that limit the choice: accounts or contracts that exist, a team that knows certain tools, a country where the data must stay.

### Stage 12 · System Design

**D. Detailed System Design – Low-Level Design (LLD)**

Task: "Suunnitellaan järjestelmän yksityiskohtainen toiminta". "Tässä mennään yksityiskohtiin."

The LLD covers these parts:

- Database schema
- Entity relationships
- API specifications
- Business logic
- Authentication flows
- User roles & permissions
- Data processing
- Background jobs
- Error handling
- Caching
- Logging
- Scalability
- Backup & recovery

"Tämän jälkeen kehittäjällä pitäisi olla riittävän tarkka käsitys siitä, miten järjestelmä rakennetaan."

**Work out, part by part:**

1. *Database schema.* Each table or collection, its key, its fields with their types and default values, the fields that point to another table, and which fields are required, unique or indexed.
2. *Entity relationships.* How the things in the data belong together, and the kind of each relation (one to one, one to many, many to many). Draw them as a Mermaid diagram.
3. *API specifications.* Each endpoint: its method and path, its purpose, who may call it, the request fields and the response fields with their types, and its status and error codes.
4. *Business logic.* The rules the product enforces, as plain steps: calculations, changes of state, limits. Say where each rule lives.
5. *Authentication flows.* How a user becomes known to the product, step by step: for example signing up, signing in, signing out, a forgotten password and the end of a session.
6. *User roles & permissions.* The roles, and a table of who may do what.
7. *Data processing.* How data comes in, how it is checked, changed, stored and sent on. When the product has AI and LLM components, this holds their steps too.
8. *Background jobs.* Work that runs outside the user's own request: what starts it, how often it runs, what happens when it fails.
9. *Error handling.* What can fail, what the user sees, what is tried again, what is written to the log.
10. *Caching.* What is kept ready for speed, for how long, and when it is cleared. If the product needs no caching, say so.
11. *Logging.* What is written down, what is never written down (personal data, secrets), and how long logs are kept.
12. *Scalability.* What happens at the user numbers of `BUSINESS_MODEL.md`. Which part meets its limit first, and what is done then.
13. *Backup & recovery.* What is backed up, how often, how much data may be lost and how long a restore may take.

As in every stage of this module, design the whole product that `PRD.md` defines.

**Ask the founder** about business rules that the PRD leaves open, for example: "What happens to a customer's data when they stop paying?"

### Stage 13 · Infrastructure & DevOps

Task: "Suunnitellaan hosting, ympäristöt ja julkaiseminen".

**Work out:**

1. *Hosting.* Where each part of the product runs, in which region, and why there.
2. *Ympäristöt.* The copies of the product. The copy that users use is kept apart from the copies where the product is built and tested, so that users are not disturbed while it changes (source: [AWS, What is SDLC?][aws]).
3. *Julkaiseminen.* How a change moves from the developer to the users: the packaging, the settings of each environment and the install (source: [AWS][aws]), and also the checks that run by themselves and the way back if a release fails.
4. Settings and secrets: where keys and passwords are kept, and who can reach them.
5. Monitoring: how the team learns that something is broken before the users tell them. Backups: where they are kept and how a restore is tested.
6. How users are affected when the product has a technical problem (source: [GOV.UK, How the alpha phase works][govuk]), and what they see and can do then.
7. Who has access to what.

**Ask the founder:**

1. Who must be told when the product is down, and how fast?
2. Must the data stay in a certain country or region?

### Stage 14 · Security & Privacy

Task: "Suunnitellaan tietoturva ja tietosuoja".

Security belongs to every stage of the work. It is not a check at the end (source: [AWS, What is SDLC?][aws]). So this stage starts from the early look in `SECURITY.md`, and it also checks the documents of stages 8 to 13.

**Ask the founder:**

1. In which countries are the users?
2. Who in your company may see the users' data?
3. What would be the worst thing that could leak or break?

**Work out:**

1. The data: what the product holds, whose it is, how sensitive it is.
2. The laws and rules that apply to that data and to those users.
3. The threats: who could want to misuse the product, how, and what it would cost. Say also how the list of threats is kept up to date (source: [GOV.UK, How the alpha phase works][govuk]).
4. The protection against each threat, for example signing in, permissions, encryption, secrets, checking of input, logging, and updates of the parts the product is built on.
5. Privacy: what is collected and why, where it is kept, how long, how it is removed, and how users use their rights over their data.
6. The other companies whose services handle the data: which data, where, under what terms.
7. Security in the build: the reviews and tests that are part of the development work (source: [AWS][aws]).
8. What is done when something goes wrong: who acts, who is told, in what time.

If a protection changes the architecture or the stack, update that document and write an ADR.

### E. Architecture Decision Records (ADR)

"Tämä on mielestäni erityisen tärkeä AI-skillissä."

"Jokaisesta merkittävästä teknisestä päätöksestä dokumentoidaan seuraavat asiat."

- Mitä päätettiin?
- Miksi näin päätettiin?
- Mitä vaihtoehtoja arvioitiin?
- Miksi muut vaihtoehdot hylättiin?
- Mitkä ovat päätöksen haitat ja riskit?
- Milloin päätös pitäisi arvioida uudelleen?

"Tämä on myös Microsoftin dokumentoima arkkitehtuurikäytäntö."

**How to keep the records** (source: [Microsoft Learn, Maintain an architecture decision record][msadr]):

1. A decision is significant when it changes the structure of the system, changes a key quality such as speed, safety or cost, or is hard to undo.
2. One decision, one record. A decision that comes in steps (now, later) gets one record for each step.
3. A significant technical decision gets its record when it is made, and the records are kept for the whole life of the product. Most decisions come from stage 9 on. One made earlier, for example in a provisional test, is recorded then, as proposed.
4. The records are a log that only grows. Do not go back and edit an accepted record. When a decision changes, write a new record. The new record says which record it replaces and links to it. The present status of each decision (the source names Proposed, Accepted and Superseded) is seen in the list of decisions in `ARCHITECTURE.md`.
5. Keep each record short and factual. It must be clear without any other document.
6. Do not hide the downsides. If the decision was made with low certainty, say so under "Mitkä ovat päätöksen haitat ja riskit?"
7. Keep the records with the other documents, in `ADR/`, where everyone can find them.

Write each record so that the founder can read it: plain language first, the technical detail after.

## Research process

Run the agents as SKILL.md section 8 says. In this module the agents read the vendors' and the technologies' own current pages. Prices, limits and versions change, so each of those findings carries the date it was read.

### Stage 8 · UX/UI & User Flows

| Research agent | Finds out |
|---|---|
| Flow reference agent | How products that the users already know solve the same flows, and what users complain about in them. |
| Accessibility and device agent | The accessibility requirements that apply, and the guidelines of the devices the users use. |

**Handoff to stage 9:** `USER_FLOWS.md` and `UX_UI_SPEC.md`; the flows and screens that looked hard or risky to build; what a prototype taught, if one was made; questions for stage 9 about whether each hard part can be built.

### Stage 9 · Technical Feasibility

| Research agent | Finds out |
|---|---|
| Feasibility agent | For each hard part: has it been done before, by whom, with what limits and results. |
| Buy or build agent | Which capabilities exist as ready-made services or components, of what kinds, with what limits. |
| Technical constraints agent | Limits from platforms, other companies' interfaces, terms of use and law that touch the features of the product. |

**Handoff to stage 10:** `TECHNICAL_FEASIBILITY.md` with the six answers; the risks in order; the PoC results, and each PoC still to run, marked as waiting; what is bought and what is built; the constraints the architecture must respect. If the verdict asks for changes to what was defined, the handoff goes to 03 · DEFINE.

### Stage 10 · Solution Architecture

| Research agent | Finds out |
|---|---|
| Architecture style agent | Which architecture styles fit the weighted requirements, and how products of this kind are usually put together. |
| Integration agent | For each outside system: what its interface offers, its terms, its limits and its data formats. |
| AI component agent | Only when the product has AI or LLM parts: what kind of component the task needs, and its known limits in quality, speed, cost and handling of data. |

**Handoff to stage 11:** `ARCHITECTURE.md` with the HLD and the architecture diagram; the ADRs written so far; the list of components that need a technology, each with what the technology must fulfil.

### Stage 11 · Tech Stack Selection

| Research agent | Finds out |
|---|---|
| Technology comparison agent | For each component: the real alternatives and how they compare on the requirements, maturity, upkeep and how hard it is to leave them later. One agent for each group of components when there are many. |
| Price and limits agent | The current prices and limits of each alternative, from the vendor's own pages. |
| Fit agent | Whether the chosen parts work together, and the known problems of the combination. |

**Handoff to stage 12:** `TECH_STACK.md`; one ADR for each significant choice; the conventions and limits of the chosen technologies that the detailed design must follow.

### Stage 12 · System Design

| Research agent | Finds out |
|---|---|
| Data model agent | How data of this kind is best modelled in the chosen database, and the known traps. |
| Interface agent | The exact contracts of the outside interfaces the product calls, and the conventions of the chosen tools for the product's own API. |
| Pattern agent | The documented way to do sign-in flows, background jobs, caching, error handling, logging and backups with the chosen technologies. |

**Handoff to stage 13:** `DATABASE_SCHEMA.md`, `API_SPEC.md` and the detailed design in `ARCHITECTURE.md`; what the design needs from hosting, environments and publishing; the points where security must look closer.

### Stage 13 · Infrastructure & DevOps

| Research agent | Finds out |
|---|---|
| Hosting agent | The hosting options for the chosen stack: regions, limits and the steps where the price jumps. |
| Operations agent | The documented way to publish, monitor and back up with the chosen stack. |

**Handoff to stage 14:** `INFRASTRUCTURE.md`; where the data is kept and who can reach it; the open security questions.

### Stage 14 · Security & Privacy

| Research agent | Finds out |
|---|---|
| Regulation agent | The laws and rules for this data, these users and these countries, from the authorities' own pages. |
| Threat agent | The known threats and weak points of products of this kind and of the chosen stack. |
| Vendor data agent | How each outside service in the stack handles data: where, under what terms. |

**Handoff to 05 · PLAN:** all documents of this module; all ADRs; the list of services with what drives their cost; the risks that the plan must take first; the security tests that the testing strategy must hold; each decision that still waits for an unverified point (the readiness rule of SKILL.md section 8).

### E. Architecture Decision Records (ADR)

The ADRs need no agents of their own. The research behind a decision comes from the agents of the stage where it is made. Each record links to that research in its answers.

## Document templates

| Document | Template | Stage |
|---|---|---|
| `USER_FLOWS.md` | `templates/USER_FLOWS.md` | 8 |
| `UX_UI_SPEC.md` | `templates/UX_UI_SPEC.md` | 8 |
| `TECHNICAL_FEASIBILITY.md` | `templates/TECHNICAL_FEASIBILITY.md` | 9 (started in stage 2) |
| `ARCHITECTURE.md` | `templates/ARCHITECTURE.md` | 10: "High-Level Design (HLD)" and the architecture diagram. 12: "Detailed System Design (LLD)". |
| `TECH_STACK.md` | `templates/TECH_STACK.md` | 11 |
| `DATABASE_SCHEMA.md` | `templates/DATABASE_SCHEMA.md` | 12: Database schema and Entity relationships |
| `API_SPEC.md` | `templates/API_SPEC.md` | 12: API specifications |
| `INFRASTRUCTURE.md` | `templates/INFRASTRUCTURE.md` | 13 |
| `SECURITY.md` | `templates/SECURITY.md` | 14 (started in stage 2) |
| `ADR/` | `templates/ADR/ADR-TEMPLATE.md` | One file for each significant technical decision, when it is made: most in stages 9 to 14 |

Where the 13 parts of the LLD are written:

1. Database schema and Entity relationships: `DATABASE_SCHEMA.md`.
2. API specifications: `API_SPEC.md`.
3. The other ten parts: `ARCHITECTURE.md`, under "Detailed System Design (LLD)".
4. `ARCHITECTURE.md` holds the detailed design of Authentication flows, User roles & permissions, Logging, Scalability and Backup & recovery. `SECURITY.md` says how they are kept safe. `INFRASTRUCTURE.md` says how they are run: monitoring, where the backups and logs are, how a restore is tested, what is done when a limit is met. Both link back to `ARCHITECTURE.md` and do not write the design again.

## Quality criteria

### Stage 8 · UX/UI & User Flows

Good enough to move on when:

1. Every user story has a flow, and every flow has its error paths.
2. Every screen has its purpose, content, actions and states.
3. The words on the screens are written, also the error messages.
4. Accessibility is planned, and the plan is written in `UX_UI_SPEC.md`.
5. The founder can follow each flow and says it is how the product should be used.

### Stage 9 · Technical Feasibility

Good enough to move on when:

1. Each of the six questions has an answer with evidence.
2. Every large risk has a way to make it smaller, or a PoC with a pass rule. If a PoC that decides whether the product can be built has not passed yet, the readiness rule of SKILL.md section 8 applies.
3. The list of what is bought and what is built covers every feature of the product.
4. The founder has heard the verdict in plain words.
5. The product's tech stack is not chosen yet. A technology used in a PoC is marked as provisional.

Must go back to 03 · DEFINE ("Tekniset rajoitteet") when a feature cannot be built as defined.

### Stage 10 · Solution Architecture

Good enough to move on when:

1. Each of the ten parts of the HLD is described, or marked as not needed with a reason.
2. The architecture diagram exists and shows every part and every relation.
3. The architecture style is chosen from the weighted requirements, and an ADR says why.
4. Every feature of the product can be followed through the diagram.
5. The design is no more complex than the requirements demand.

Must go back to 03 · DEFINE ("Tekniset rajoitteet") when no architecture meets a requirement within the constraints.

### Stage 11 · Tech Stack Selection

Good enough to move on when:

1. Every component that needs a technology has one, with the alternatives that were compared.
2. Every choice points to the requirement or constraint it follows from.
3. Prices and limits come from the vendors' own pages and carry a date.
4. Each significant choice has an ADR.
5. The founder has heard in plain words what each part does and why it was chosen.
6. It was checked that the chosen parts work together.

Must go back to 03 · DEFINE ("Tekniset rajoitteet") when no technology meets a requirement at a cost the business model can carry.

### Stage 12 · System Design

Good enough to move on when:

1. Each of the 13 parts of the LLD is written, or marked as not needed with a reason.
2. For every user story one can name what carries it: the screen, the endpoint, the tables and the rules, as far as the story has them.
3. The schema, the API and the flows do not contradict each other.
4. A developer who was not in the conversation has an exact enough view of how the system is built.

Must go back to 03 · DEFINE ("Tekniset rajoitteet") when the detail shows that a requirement contradicts another or cannot be met.

### Stage 13 · Infrastructure & DevOps

Good enough to move on when:

1. Hosting, environments and publishing are each described.
2. The way from a change to the users is written step by step, with the way back.
3. Backups, monitoring and secrets are covered.
4. It is written what users see when something fails.

### Stage 14 · Security & Privacy

Good enough to move on when:

1. All the data the product holds is listed with its sensitivity.
2. The laws and rules that apply are named with sources.
3. Each threat has a protection, or a written reason why the risk is accepted.
4. The privacy part says what is collected, why, where, how long, and how it is removed.
5. The documents of stages 8 to 13 were checked against this document and fixed where needed.

Must go back to 03 · DEFINE ("Tekniset rajoitteet") when a law or a risk forbids a feature as it is defined.

### E. Architecture Decision Records (ADR)

Good enough when:

1. Every significant technical decision made so far has a record.
2. Every record answers all six questions.
3. No accepted record was edited afterwards. A changed decision has a new record that says which record it replaces and links to it. The list of decisions in `ARCHITECTURE.md` shows the present status of each decision.
4. The founder can read each record and understand what was decided and why.

### The module as a whole

Move on to 05 · PLAN when all stages above are good enough and the documents do not contradict each other. If an unverified point is left that a decision needed for the build rests on, planning may go on only provisionally, under the readiness rule of SKILL.md section 8.

[aws]: https://aws.amazon.com/what-is/sdlc/
[govuk]: https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works
[defra]: https://digital.defra.gov.uk/content/working-in-alpha
[msstyles]: https://learn.microsoft.com/azure/architecture/guide/architecture-styles/
[msadr]: https://learn.microsoft.com/azure/well-architected/architect-role/architecture-decision-record
