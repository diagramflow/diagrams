"""Keep the library's Markdown usable directly from a checkout."""

import re
from pathlib import Path

from scripts.generate import gen_apidoc

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
IMAGE = re.compile(r'!\[[^\]]*\]\(([^)]+)\)|<img\b[^>]*\bsrc="([^"]+)"')


def test_local_images_resolve() -> None:
    """Check Markdown illustrations and inline provider icons without network access."""
    missing = []
    for page in [ROOT / "README.md", *DOCS.rglob("*.md")]:
        for markdown, html in IMAGE.findall(page.read_text(encoding="utf-8")):
            source = markdown or html
            if source.startswith(("https://", "http://")):
                continue
            path = (page.parent / source).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():
                missing.append(f"{page.relative_to(ROOT)}: {source}")
    assert not missing, f"{len(missing)} invalid image references: {missing[:5]}"


def test_reader_navigation_covers_every_guide_and_catalog() -> None:
    """New pages must be discoverable from the library's documentation index."""
    index = (DOCS / "README.md").read_text(encoding="utf-8")
    for folder in ("getting-started", "guides", "nodes"):
        for page in (DOCS / folder).glob("*.md"):
            assert f"]({page.relative_to(DOCS).as_posix()})" in index, page.name


def test_provider_template_uses_packaged_icons() -> None:
    """Regeneration must preserve paths relative to docs/nodes/."""
    rendered = gen_apidoc("aws", {"compute": (["ec2.png"], "resources/aws/compute")})
    assert 'src="../../resources/aws/compute/ec2.png"' in rendered
    assert "diagrams.aws.compute.EC2" in rendered
