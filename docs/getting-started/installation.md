---
id: installation
title: Installation
---

DiagramFlow's distribution requires Python 3.9 or later in the Python 3 series,
Git for a fresh install, and [Graphviz](https://graphviz.org/download/) on your
PATH. Check the interpreter and renderer before installing.

```shell
python --version
dot -V
```

Install the reviewed Git tag in your project's virtual environment. The package
on PyPI shares the import name and has a separate release history.

```shell
python -m pip install "diagrams @ git+https://github.com/diagramflow/diagrams@v1.0.0"
```

Runtime services pin the Git tag and use a frozen lockfile. If fetching the
tag fails, resolve Git access before retrying. See the
[release policy](/docs/maintenance.md#release-policy).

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
