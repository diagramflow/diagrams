# Diagrams Documentation

Read the Python library guides directly on GitHub or in a local Markdown
viewer. Start with [installation and your first diagram](getting-started/installation.md)
or explore the [worked examples](getting-started/examples.md).

| Example | Python source | Rendered diagram |
| --- | --- | --- |
| Event processing on AWS | [Code](getting-started/examples.md#event-processing-on-aws) · [Screenshot](../assets/img/examples/event_processing_code.png) | [Preview](../assets/img/examples/event_processing_diagram.png) |
| Message collection on GCP | [Code](getting-started/examples.md#message-collecting-system-on-gcp) · [Screenshot](../assets/img/examples/message_collecting_code.png) | [Preview](../assets/img/examples/message_collecting_diagram.png) |

## Guides

1. [Diagrams](guides/diagram.md) covers output formats and layout options.
2. [Nodes](guides/node.md) introduces providers, resources and connections.
3. [Clusters](guides/cluster.md) groups related nodes.
4. [Edges](guides/edge.md) explains direction, labels and styling.

## Node catalogs

| Category | Providers and guides |
| --- | --- |
| Cloud | [AWS](nodes/aws.md), [Azure](nodes/azure.md), [Google Cloud](nodes/gcp.md), [Alibaba Cloud](nodes/alibabacloud.md), [DigitalOcean](nodes/digitalocean.md), [IBM](nodes/ibm.md), [Oracle Cloud](nodes/oci.md), [Outscale](nodes/outscale.md) |
| Infrastructure | [On-premises](nodes/onprem.md), [Kubernetes](nodes/k8s.md), [OpenStack](nodes/openstack.md) |
| Services and development | [Elastic](nodes/elastic.md), [Firebase](nodes/firebase.md), [GIS](nodes/gis.md), [Programming](nodes/programming.md), [SaaS](nodes/saas.md) |
| Other representations | [Generic](nodes/generic.md), [C4](nodes/c4.md), [Custom icons](nodes/custom.md) |

## Current Contracts

- [Public package overview](../README.md) — installation, supported public use,
  and package entry points.
- [Maintenance](maintenance.md) — compatibility, release, security, and
  runtime-consumer policy.
- [Development](../DEVELOPMENT.md) — local development environments and legacy
  contributor commands.
- [Contributing](../CONTRIBUTING.md) — contribution workflow.
- [Agent guide](../AGENTS.md) — task routing, boundaries, commands, and security
  constraints.

## Lifecycle And Provenance

- [Upstream provenance](../UPSTREAM.md) — immutable source snapshot and ownership
  transfer boundary.
- [Release history](../CHANGELOG.md) and [release index](releases/README.md)
  — historical shipped evidence; these do not replace current contracts.
- [Migration index](migrations/README.md) — compatibility-impacting
  consumer guidance between DiagramFlow releases.
- [Decision index](decisions/README.md) — active repository-local
  architectural decisions, when any are introduced.

## Verification

Use Python 3.11 with Graphviz available on `PATH` for the release gate:

```bash
uv sync --all-groups --frozen
uv run pytest
```

The compatibility workflow additionally renders a fixed corpus with upstream
`diagrams==0.25.1` and compares it with the candidate package.
