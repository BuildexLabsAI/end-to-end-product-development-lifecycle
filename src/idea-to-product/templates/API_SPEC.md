# API_SPEC.md

Sisältö: "Rajapinnat"

Written in stage 12 (04 · DESIGN). It holds the LLD part API specifications.

## The interfaces in plain language

A short explanation for the founder: which parts talk to each other and to the outside, and about what.

## Common rules

The rules every endpoint follows: naming, formats, versions, limits on use.

## Signing in to the API

How a caller proves who it is, with a link to SECURITY.md.

## Endpoints

For each endpoint: its method and path, its purpose, who may call it, the request fields and the response fields with their types, its status and error codes, and the user stories it serves.

## Errors

The form of an error answer and the list of errors each endpoint can give.

## Outside interfaces the product calls

For each outside interface: what is called, what for, its limits, and what the product does when it does not answer.

## Messages the product receives from outside

Each message another system sends to the product, how it is checked, and what it starts.

## Sources

The link of every outside interface's own documentation, with the date it was read.

## Linked documents

Links to ARCHITECTURE.md, DATABASE_SCHEMA.md, SECURITY.md and USER_STORIES.md.
