# Contribution Guide

Do not edit the node class files under `diagrams/` by hand; they are generated
from image resources. Set up your environment with
[DEVELOPMENT.md](DEVELOPMENT.md).

## Update Nodes

Node classes are generated from image resource files: `diagrams.aws.compute.EC2`
comes from `resources/aws/compute/ec2.png`. To add or update nodes, add or
replace images under `resources/<provider>/<type>/<image>`, resized to at most
256 pixels wide or high:

```shell
# ImageMagick
convert -resize 256 my_big_image.jpg my_image.jpg

# or FFmpeg
ffmpeg -i my_big_image.jpg -vf scale=w=256:h=256:force_original_aspect_ratio=decrease my_image.png
```

Then run `./autogen.sh` to regenerate the node classes.

> `autogen.sh` needs the [round](https://github.com/mingrammer/round),
> [black](https://pypi.org/project/black), and [inkscape](https://inkscape.org/ko/release)
> command line tools, which clean the resource filenames and format the
> generated code. macOS users can install inkscape via Homebrew, or use the
> Docker image from the development guide.

### Azure Icons

Download and unzip the
[Azure icons](https://learn.microsoft.com/en-us/azure/architecture/icons/),
then run inside `Azure_Public_Service_Icons/Icons/`:

```bash
# Rename some diretories
mv ai\ +\ machine\ learning/ aimachinelearning/
mv app\ services/ appservices
mv azure\ stack/ azurestack
mv azure\ ecosystem/ azureecosystem
mv management\ +\ governance/ managementgovernance
mv  mixed\ reality mixedreality
mv new\ icons/ newicons
#  Convert Name to name
rename -f 'y/A-Z/a-z/' ./*/*
# Create png files and eliminate ?????-icon-service from namefile
find . -type f -name "*.svg" -exec bash -c 'inkscape -h 256  --export-filename="${0%.svg}.png" "$0";mv "${0%.svg}.png" "$(echo "${0%.svg}.png" | sed -r 's/[0-9]{5}-icon-service-//')"' {} \;
# Delete svg files
find . -type f -name "*.svg" -exec bash -c 'rm "$0"' {} \;
```

If autogen fails afterwards, the cause is usually a `+` left in a filename.

## Add A New Provider

In addition to the image steps above:

- add the provider code to the `providers` variable in `autogen.sh`;
- in `config.py`, add the provider code to `providers`, add a `FILE_PREFIXES`
  entry (optionally an `UPPER_WORDS` entry), and add an `ALIASES` entry;
- in `scripts/resource.py`, add a `cleaner_<provider>` function modeled on the
  existing ones and register it in `cleaners`;
- add the provider to the `Nodes` array in `website/sidebars.json`;
- add `diagrams/<provider>/__init__.py` modeled on an existing provider.

## Update Aliases

Aliases such as `aws.compute.ECS` for `aws.compute.ElasticContainerService`
are generated from the `ALIASES` map in [config.py](config.py). Edit the map,
then run `./autogen.sh`.

## Run Tests

Graphviz must be on `PATH`.

```shell
uv sync --all-groups
uv run pytest
```

## Documentation Website

The [Docusaurus](https://docusaurus.io/) site in `website/` renders the
Markdown under `docs/`:

```bash
cd website/
npm i
npm run start
```

The site serves on [http://localhost:3000](http://localhost:3000).
