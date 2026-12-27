# 02 · VALIDATE

"02 · VALIDATE – Tutkimus ja oletusten testaus"

Stages of this module, word for word from the stage table:

| # | Vaihe | Mitä tehdään | Päärooli |
|---|---|---|---|
| 3 | Market & Competitor Research | Tutkitaan markkinaa ja olemassa olevia ratkaisuja | Product Strategist |
| 4 | Idea Validation | Testataan oletuksia ja kysyntää | Product Manager |

Roles: stage 3, Product Strategist – "Kannattaako tämä rakentaa?" Stage 4, Product Manager – "Mitä rakennetaan?"

The work comes here from 01 · DISCOVER. It goes on to 03 · DEFINE, or back to 01 · DISCOVER through the back-loop "Idea vaatii muutoksia".

The product's tech stack is chosen in stage 11. Stage 3 suggests no technology. A technology may be named as the founder's own constraint. In stage 4 a technology may be used provisionally in a small technical test, clearly marked as provisional and not as the choice of the stack.

## Methodology

### Stage 3 · Market & Competitor Research

Task: "Tutkitaan markkinaa ja olemassa olevia ratkaisuja". The stage answers the Product Strategist's question from the side of the market: "Kannattaako tämä rakentaa?"

**Ask the founder:**

1. Which products or companies do you know that solve the same problem?
2. Why would a user choose yours and not theirs?
3. In which country, language and kind of customer do you want to start?
4. What do you think a customer would pay, and why that amount?
5. How would the first customers hear about the product?

**Work out:**

1. The market: who buys, how many of them there are, what they pay today, where the market is going.
2. The first market: the group where the product starts.
3. The existing solutions, in three kinds: direct competitors, other ways to solve the same problem, and doing nothing or getting by with what there is.
4. For each important solution: what it does, for whom, at what price, where it is strong, where it is weak.
5. What users say about the existing solutions: what they praise and what they complain about.
6. The gap: what the existing solutions do not solve, and for whom.
7. Your answer to "Kannattaako tämä rakentaa?" with the reasons.

Tell the founder plainly when the research speaks against the idea.

### Stage 4 · Idea Validation

Task: "Testataan oletuksia ja kysyntää". "Riskialttiita oletuksia voidaan testata prototyypeillä ennen varsinaista rakentamista."

The method is to find the riskiest assumptions and test them (source: [GOV.UK, How the alpha phase works][govuk]), starting with the riskiest (source: [Defra, Working in the alpha phase][defra]).

**Steps:**

1. Take the list of assumptions from stage 2 and add the ones stage 3 brought up.
2. Order them by risk. An assumption is risky when the product fails if it is wrong, and when there is little evidence for it.
3. For each of the riskiest ones, plan the smallest test that can show it wrong.
4. Before the test, write down the result that counts as a pass.
5. Run the test, or help the founder run it.
6. Write down the result and what it means.

**Kinds of tests:**

1. Talks with people who could be users. Write the questions for the founder.
2. A prototype. It can be a sketch on paper, a document, or a model that can be clicked. It is often enough to build the part that the assumption is about, which is often the hardest part and not the whole product. Expect to throw away any code of the prototype, and many of the ideas that were tested (source: [GOV.UK, How the alpha phase works][govuk]).
3. A test of demand. For example a simple page that describes the product and asks people to sign up.
4. A small technical test, when the risky assumption is technical. It may try a certain service or technology, marked as provisional and not as the choice of the stack. Note it for stage 9, which asks "Tarvitaanko Proof of Concept (PoC)?"

The tests can be run with a small group of users. For a prototype, the aim is enough feedback on it to decide whether to go on (source: [G-Cloud 15 service definition, page 25][gc15]). In the source, this phase takes on the risky assumptions and ends in clarity on a preferred approach (source: [G-Cloud 14 service definition, page 4][gc14]).

**Ask the founder:**

1. Which people can you reach for the tests, and how many?
2. Which result would make you change the idea? Which result would make you stop?
3. How much time and money can go into the tests?

**Decide after the tests.** There are three outcomes:

1. The idea holds: go on to 03 · DEFINE.
2. "Idea vaatii muutoksia": go back to 01 · DISCOVER with what was learned.
3. The idea does not hold: say so. Stopping is a valid result of testing, and reaching that decision is a good use of the time spent (sources: [GOV.UK][govuk]; [Defra][defra]). The founder decides whether to stop.

## Research process

Run the agents as SKILL.md section 8 says.

### Stage 3 · Market & Competitor Research

| Research agent | Finds out |
|---|---|
| Market agent | The size of the market, its growth, the customer groups and what they pay today. Every figure with its primary source. |
| Competitor mapping agent | Every existing solution: direct competitors, other ways to solve the problem, and how people get by without any product. |
| Competitor teardown agent | For the most important solutions: features, prices, how they earn money, strong and weak points. |
| Customer voice agent | What users say about the existing solutions in reviews and public discussions. |

**Handoff to stage 4:**

1. `MARKET_RESEARCH.md` with the market, the competitors and the gap.
2. Your answer to "Kannattaako tämä rakentaa?" from the side of the market.
3. New assumptions that the research brought up.
4. Questions for stage 4: which assumptions must be tested before anything is defined.

### Stage 4 · Idea Validation

| Research agent | Finds out |
|---|---|
| Demand evidence agent | Public signs of demand: how many people look for a solution, how the existing solutions are doing, what people already pay for. |
| Assumption evidence agent | For each of the riskiest assumptions: evidence for it and against it that already exists, such as studies and cases where a similar assumption held or failed. |

The agents find what is already known. The tests with real people bring what is not yet known. Use both.

**Handoff to 03 · DEFINE** (or to 01 · DISCOVER, if the idea needs changes):

1. The tested assumptions: test, pass rule, result.
2. The assumptions that are still untested, and the risk of each.
3. The decision: go on, change the idea, or stop.
4. What the tests taught about the users and their needs.
5. Questions for stage 5: what the vision, the competitive advantage and the business model must take into account.

## Document templates

| Document | Template | What this module writes |
|---|---|---|
| `MARKET_RESEARCH.md` | `templates/MARKET_RESEARCH.md` | Stage 3: the market, the competitors, the customer voice, the gap. Stage 4: "Demand evidence", "Assumption tests", "Decision after validation". |
| `PRODUCT_VISION.md` | `templates/PRODUCT_VISION.md` | Update "Assumptions" and "Users and their needs" when the tests change them. |
| `ADR/` | `templates/ADR/ADR-TEMPLATE.md` | Stage 4: a record when a significant technical decision is made in a provisional test. It is recorded then, as proposed. |

`MARKET_RESEARCH.md` links to `PRODUCT_VISION.md` for the problem and the users. It does not repeat them.

## Quality criteria

### Stage 3 · Market & Competitor Research

Good enough to move on when:

1. Every figure about the market has a source.
2. The list of existing solutions covers the three kinds: direct competitors, other ways, and doing nothing. When a kind was looked for and not found, it says so.
3. The most important solutions are described with features, price, strong points and weak points.
4. The gap is said in one or two sentences, and it rests on what users say, not on a guess. When research finds no usable words of users, the gap is written as an unverified hypothesis, with the missing evidence and the decision that depends on it, and is tested with real people in stage 4.
5. "Kannattaako tämä rakentaa?" has a plain answer with reasons.

Not good enough: run the missing research again with a narrower question. If a figure or other evidence still cannot be found, go on provisionally to stage 4 as SKILL.md section 8 says. Never invent evidence.

### Stage 4 · Idea Validation

Good enough to move on when:

1. The assumptions are in order of risk.
2. Each of the riskiest assumptions has a test, a pass rule that was written before the test, and a result. One that could not be tested is written down as still untested, with the decision that waits for it. The decision of point 4 then says that it was made without that test.
3. Evidence from research and results from tests are kept apart.
4. The decision is written: go on, change the idea, or stop.
5. The founder has heard the result in plain words, also when it is bad news.

Must go back to 01 · DISCOVER ("Idea vaatii muutoksia") when a test shows that the users, the problem or the need are not what the idea assumed. Take the test results with you.

[govuk]: https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works
[defra]: https://digital.defra.gov.uk/content/working-in-alpha
[gc14]: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/700364/527904981750870-service-definition-document-2024-04-26-1313.pdf
[gc15]: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92782/656463818172413-service-definition-document-2026-01-29-1634.pdf
