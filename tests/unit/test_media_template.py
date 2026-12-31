"""Regression checks for comic media controls and missing animations."""
import json
from pathlib import Path
from html.parser import HTMLParser
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parents[2]


class MediaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.videos = []
        self.buttons = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "video" and attrs.get("class") == "gibi-video":
            self.videos.append(attrs)
        if tag == "button" and attrs.get("class") == "gibi-play":
            self.buttons.append(attrs)


def test_chapter_media_has_explicit_controls_no_loop_or_distortion():
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape())
    template = env.get_template("capitulo.html")
    chapters = json.loads((ROOT / "data" / "capitulos.json").read_text(encoding="utf-8"))
    for chapter in chapters:
        if not chapter["disponivel"]:
            continue
        html = template.render(capitulo=chapter, animacao_disponivel=False, request={})
        parser = MediaParser()
        parser.feed(html)
        expected = sum(bool(q.get("video_quadro")) for q in chapter["quadros"])
        assert len(parser.videos) == len(parser.buttons) == expected
        assert all("loop" not in v and v.get("preload") == "none" for v in parser.videos)
        assert all(b.get("aria-pressed") == "false" and b.get("type") == "button" for b in parser.buttons)
        assert "object-fit: contain" in html
        assert "<lottie-player" not in html
