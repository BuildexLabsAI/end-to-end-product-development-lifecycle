# ARCHITECTURE.md

Sisältö: "Tekninen arkkitehtuuri ja kaaviot"

Written in stage 10 (the HLD) and stage 12 (the LLD), both in 04 · DESIGN.

## The architecture in plain language

A short explanation for the founder: what the parts are and how they work together.

## Requirements that shape the architecture

The business drivers and the requirements for quality from PRD.md, in order of weight.

## Architecture style

The chosen style, why it fits the requirements, what it costs, and the link to its record in ADR/.

## Architecture diagram

A Mermaid diagram that shows every part of the system and the relations between them.

## High-Level Design (HLD)

Part B, the Solution Architecture: "Suunnitellaan tuotteen tekninen kokonaiskuva."

### Frontend

What the user-facing part is responsible for and what it needs from the other parts.

### Backend

What the server-side part is responsible for and what it needs from the other parts.

### Database

What data is stored, in what kind of store, and which parts read and write it.

### Authentication

How the system knows who the user is, at the level of parts.

### API:t

The interfaces between the parts and towards the outside, by purpose.

### AI- ja LLM-komponentit

What the AI parts do, what they get as input and give as output, or the reason the product needs none.

### Ulkoiset integraatiot

Each outside system the product talks to, what for, and in which direction data moves.

### Cloud infrastructure

Where the parts run, at the level of kinds of services, with a link to INFRASTRUCTURE.md.

### Data flows

What data moves, from where to where, and when, for the main uses of the product.

### Järjestelmän komponenttien väliset suhteet

Which part depends on which, and what happens to the others when one fails.

## Detailed System Design (LLD)

Part D, the Low-Level Design: "Tässä mennään yksityiskohtiin."

### Database schema

A link to DATABASE_SCHEMA.md, where the schema is written.

### Entity relationships

A link to DATABASE_SCHEMA.md, where the relationships and their diagram are written.

### API specifications

A link to API_SPEC.md, where every endpoint is written.

### Business logic

The rules the product enforces, as plain steps, and where each rule lives.

### Authentication flows

How a user becomes known to the product, step by step (for example signing up, signing in, signing out, a forgotten password and the end of a session), with a link to SECURITY.md.

### User roles & permissions

The roles and a table of who may do what, with a link to SECURITY.md.

### Data processing

How data comes in, is checked, changed, stored and sent on, also through the AI parts when the product has them.

### Background jobs

Each job that runs outside the user's own request: what starts it, how often, and what happens when it fails.

### Error handling

What can fail, what the user sees, what is tried again, and what is written to the log.

### Caching

What is kept ready for speed, for how long, and when it is cleared, or the reason none is needed yet.

### Logging

What is written down, what is never written down, and how long logs are kept.

### Scalability

What happens as the user numbers grow, which part meets its limit first, and what is done then.

### Backup & recovery

What is backed up, how often, and how much data and time a restore may cost, with a link to INFRASTRUCTURE.md.

## Decisions

A list of all the records in ADR/, with links and the present status of each decision: proposed, accepted, or replaced by a later record (with its number).

## Sources

The link of every source behind a claim in this document.

## Linked documents

Links to PRD.md, TECHNICAL_FEASIBILITY.md, TECH_STACK.md, DATABASE_SCHEMA.md, API_SPEC.md, SECURITY.md and INFRASTRUCTURE.md.
