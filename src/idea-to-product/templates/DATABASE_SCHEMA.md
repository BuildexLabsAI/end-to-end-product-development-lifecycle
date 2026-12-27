# DATABASE_SCHEMA.md

Sisältö: "Tietokantarakenne"

Written in stage 12 (04 · DESIGN). It holds the LLD parts Database schema and Entity relationships.

## The data in plain language

A short explanation for the founder: what things the product remembers and how they belong together.

## Database schema

Each table or collection with its key, its fields with their types and default values, the fields that point to another table, and which fields are required, unique or indexed.

## Entity relationships

A Mermaid diagram of how the things in the data relate, and one line for each relation with its kind (one to one, one to many, many to many).

## Rules of the data

The rules the database itself must keep, for example what cannot be empty or cannot be removed while something else points to it.

## Who may read and write

For each table: which user roles may see and change its rows, with a link to SECURITY.md.

## Sensitive data

The fields that hold personal or otherwise sensitive data, and how each is protected.

## Changes to the schema

How the schema is changed after the launch without losing data.

## Linked documents

Links to ARCHITECTURE.md, API_SPEC.md, SECURITY.md and TECH_STACK.md.
