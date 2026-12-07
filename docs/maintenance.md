# Maintenance

This repository is DiagramFlow's independent, public distribution of the
`diagrams` Python package.

## Compatibility Contract

`v1.0.0` is a compatibility release based on upstream `mingrammer/diagrams
v0.25.1` at commit `dd0763d939f377c99898951a489e813c0360cd4a`. Maintain
compatibility for:

- the Python package name and namespace `diagrams`;
- public modules and provider classes;
- packaged resources under `resources/`;
- Graphviz-facing rendering behavior;
- runtime dependency bounds, unless a reviewed release changes them.

## Release Policy

- Use Semantic Versioning with immutable annotated tags such as `v1.0.0`.
- Never move an existing release tag; ship fixes as new versions.
- Do not publish wheels or source distributions to PyPI.
- Do not configure automatic upstream synchronization.

## Release Gate

Python 3.11 with Graphviz on `PATH` is the release baseline, even though
package metadata and CI cover Python 3.9 through 3.13:

```bash
uv sync --all-groups --frozen
uv run pytest
```

The compatibility workflow additionally renders a fixed corpus with upstream
`diagrams==0.25.1` and compares it with the candidate package.

## Security And Operations

DiagramFlow owns security maintenance after the snapshot. Treat dependency,
Python, Graphviz, and packaged-resource issues as DiagramFlow-owned even when
the code came from upstream. Runtime services consume this repository from a
public Git tag with a frozen lockfile; a failed Git fetch during a build must
fail the build, not fall back to PyPI.

## Consumer Compatibility

- Diagram Service may emit only public `diagrams` imports supported by the
  selected release.
- Generate Service resolves the public Git tag to an exact commit in
  `uv.lock`, builds it into the container image, and has no runtime dependency
  on GitHub.
- Consumer HTTP contracts, `.df` conversion ownership, and subprocess isolation
  remain outside this library.
- Before adopting a new release, verify the library import/resource corpus,
  Diagram Service node-registry imports, and Generate Service PNG/JPG/SVG
  execution.

If a build cannot resolve the immutable Git source, stop the build and retain
the last verified container image. If a rendering regression appears after
deployment, roll back the consumer image and release a new semantic version;
never move an existing tag.
