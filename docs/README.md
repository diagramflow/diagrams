# Diagrams Documentation

Maintainer router for DiagramFlow's independently governed public `diagrams`
distribution. The repository is a shared Python library, not a DiagramFlow
backend service, so it owns no service API, database, event, or deployment
documentation.

## Current Contracts

- [Maintenance](/diagrams/docs/maintenance.md): compatibility, release,
  security, and consumer policy, plus the release-gate commands.
- [Package overview](/diagrams/README.md): installation and public use.
- [Development](/diagrams/DEVELOPMENT.md): Docker and macOS environments.
- [Contributing](/diagrams/CONTRIBUTING.md): node, provider, alias, and
  website changes.
- [Maintainer guide](/diagrams/AGENTS.md): task routing, boundaries, and
  guardrails.

## Lifecycle And Provenance

- [Upstream provenance](/diagrams/UPSTREAM.md): immutable source snapshot and
  ownership boundary.
- [Release index](/diagrams/docs/releases/README.md) and
  [release history](/diagrams/CHANGELOG.md): shipped evidence, not current
  contracts.
- [Migration index](/diagrams/docs/migrations/README.md):
  compatibility-impacting consumer guidance between DiagramFlow releases.
- [Decision index](/diagrams/docs/decisions/README.md): repository-local
  architectural decisions, when any are introduced.
