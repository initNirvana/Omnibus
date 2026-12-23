import tomllib
from pathlib import Path

ROOT = Path(__file__).parent


def _pages(item):
    if isinstance(item, str):
        return [item]
    children = item.values() if isinstance(item, dict) else item
    return [page for child in children for page in _pages(child)]


def test_every_document_is_in_the_site_menu():
    nav = tomllib.loads((ROOT / "zensical.toml").read_text("utf-8"))["project"]["nav"]
    docs = ROOT / "docs"
    assert sorted(_pages(nav)) == sorted(
        p.relative_to(docs).as_posix() for p in docs.rglob("*.md")
    )
