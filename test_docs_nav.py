import tomllib
from pathlib import Path

ROOT = Path(__file__).parent


def test_every_chapter_is_in_the_site_menu():
    nav = tomllib.loads((ROOT / "zensical.toml").read_text("utf-8"))["project"]["nav"]
    chapters = next(item["장별"] for item in nav if "장별" in item)
    listed = [path for chapter in chapters for path in chapter.values()]
    docs = ROOT / "docs"
    assert listed == sorted(
        p.relative_to(docs).as_posix() for p in docs.glob("updates/*.md")
    )
