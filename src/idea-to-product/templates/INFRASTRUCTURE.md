# INFRASTRUCTURE.md

Sisältö: "Infrastruktuuri"

Written in stage 13 (04 · DESIGN): "Suunnitellaan hosting, ympäristöt ja julkaiseminen".

## The infrastructure in plain language

A short explanation for the founder: where the product runs and how a change reaches the users.

## Hosting

Where each part of the product runs, in which region, and why there.

## Environments

The copies of the product (for building, for testing, for the users), what each is for, and how they differ.

## Publishing

How a change moves from the developer to the users, step by step: the checks, the packaging, the settings, the install.

## The way back

How a bad release is taken out, and how that is tested.

## Settings and secrets

Where keys and passwords are kept, and who can reach them.

## Monitoring and logs

What is watched, what raises an alarm, who gets it, and where the logs are kept, with a link to the design under Logging in ARCHITECTURE.md (what is written down and for how long).

## Backup and recovery

Where the backups are kept and how a restore is tested, with a link to the design under Backup & recovery in ARCHITECTURE.md (what is backed up, how often, how much data and time a restore may cost).

## Growing

The operating steps when a limit is met, with a link to the design under Scalability in ARCHITECTURE.md (which part meets its limit first, and at what user numbers).

## When something fails

What users see and can do when the product has a technical problem.

## Access

Who has access to which part of the infrastructure.

## Sources

The link of every source behind a claim in this document, with the date it was read.

## Linked documents

Links to ARCHITECTURE.md, TECH_STACK.md, SECURITY.md and COST_ESTIMATION.md.
