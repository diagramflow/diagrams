---
id: installation
title: Installation
---

**diagrams** requires **Python 3.9** or higher, check your Python version first.

**diagrams** uses [Graphviz](https://www.graphviz.org/) to render the diagram, so you need to [install Graphviz](https://graphviz.gitlab.io/download/) to use it.

> macOS users using [Homebrew](https://brew.sh) can install Graphviz via `brew install graphviz` . Similarly, Windows users with [Chocolatey](https://chocolatey.org) installed can run `choco install graphviz` or use [Winget](https://learn.microsoft.com/windows/package-manager/) via `winget install Graphviz.Graphviz -i`.

After installing Graphviz (or if you already have it), install **diagrams** from an
immutable Git tag of the DiagramFlow distribution. It is not published to PyPI; the PyPI
`diagrams` package is the upstream project.

```shell
# using pip (pip3)
$ pip install "diagrams @ git+https://github.com/diagramflow/diagrams@v1.0.0"

# using uv in a project
$ uv add "diagrams @ git+https://github.com/diagramflow/diagrams" --tag v1.0.0
```

## Quick Start

```python
# diagram.py
from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram("Web Service", show=False):
    ELB("lb") >> EC2("web") >> RDS("userdb")
```

To generate the diagram, run:

```shell
$ python diagram.py
```

This generates the diagram below:

![web service diagram](/img/web_service_diagram.png)

It will be saved as `web_service.png` in your working directory.

### CLI

With the `diagrams` CLI you can process one or more diagram files at once.

```shell
$ diagrams diagram1.py diagram2.py
```

## Next

See more [Examples](/docs/getting-started/examples) or see the [Guides](/docs/guides/diagram) page for more details.
