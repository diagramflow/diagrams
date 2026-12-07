# Migration Guide Index

Routes consumers to compatibility-impacting changes between DiagramFlow-owned
`diagrams` releases.

No migration is required for the initial `v1.0.0` release; it preserves the
public package name, module layout, provider classes, resources, and rendering
behavior of upstream `v0.25.1`.

Before a future incompatible release, add a versioned migration guide here and
link it from [Maintenance](/diagrams/docs/maintenance.md), the
[release history](/diagrams/CHANGELOG.md), and the affected contract. Release
notes must never be the only owner of a current consumer requirement.
