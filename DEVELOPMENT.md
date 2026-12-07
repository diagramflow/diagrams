# Development Guide

Both setups need [Graphviz](https://www.graphviz.org/) available to the
Python process; the Docker image installs it.

## Docker

Requires [Docker](https://docs.docker.com/get-docker/). From the repository
root:

1. Build the image:

    ```shell
    docker build --tag diagrams:1.0 -f ./docker/dev/Dockerfile .
    ```

2. Start a container with the source mounted:

    ```shell
    docker run -d \
    -it \
    --name diagrams \
    --mount type=bind,source="$(pwd)",target=/usr/src/diagrams \
    diagrams:1.0
    ```

3. Run the unit tests and the generator to confirm the setup:

    ```shell
    docker exec diagrams python -m unittest tests/*.py -v
    docker exec diagrams ./autogen.sh
    ```

## macOS

Requires [Python](https://www.python.org/downloads/),
[Go](https://golang.org/doc/install), [Homebrew](https://brew.sh/), and
[uv](https://docs.astral.sh/uv/). From the repository root:

1. Install the Python dependencies:

    ```shell
    uv sync --all-groups
    ```

2. Install the generator's binary dependencies:

    ```shell
    brew install imagemagick inkscape black
    go install github.com/mingrammer/round@latest
    # ln -sf ~/go/bin/round ~/.local/bin/round
    ```

3. Run the tests and the generator to confirm the setup:

    ```shell
    uv run pytest
    ./autogen.sh
    ```
