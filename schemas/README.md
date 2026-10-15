# Evidence schemas

The [evidence contract](../elephant-goldfish/references/evidence-contract.md) documents the reviewed schemas and refusal rules. Editable incomplete [templates](../elephant-goldfish/templates/) supply the four agent-authored record shapes. No external JSON Schema tool or installed dependency is required. Runtime validation was independently reviewed and tested at the [recorded snapshot](../examples/self-application/README.md); changes require fresh checks, and each task needs its own current evidence.

The validator uses bounded, closed-schema validation with exact file sets and current hashes: 1 MiB per protocol JSON, 4 MiB per ordinary input, 128 files and 16 MiB per manifest, depth 24, at most 64 object keys, and 4096 UTF-8 bytes per string. Arrays are limited to 256 except result.tests (4096) and gate.checks (1024). See the contract for additional path, ID, runner, and schema-specific constraints.

Structural validity does not prove truth of prose, user authorization, review isolation, semantic adequacy of a test, or complete dependency enumeration. Templates start incomplete and are not passing evidence. Never manufacture a success receipt, adopt source coverage that did not occur, or add status fields to closed schemas.
