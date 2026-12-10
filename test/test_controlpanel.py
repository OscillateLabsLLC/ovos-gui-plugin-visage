"""The control panel page (controlpanel.json): well formed, every label in every language, the icon there."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "ovos_gui_plugin_visage"
PAGE = json.loads((ROOT / "controlpanel.json").read_text())


def _labels(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ("title", "heading", "text", "label", "hint") and isinstance(value, str):
                yield value
            else:
                yield from _labels(value)
    elif isinstance(node, list):
        for item in node:
            yield from _labels(item)


def test_page_uses_only_visage_messages():
    sent = re.findall(r'"(?:query|send)": "([^"]+)"', json.dumps(PAGE))
    assert sent and all(m.startswith(PAGE["bus"]) for m in sent)


def test_every_label_in_every_language():
    labels = set(_labels(PAGE))
    for strings in ROOT.glob("locale/*/controlpanel.json"):
        missing = labels - set(json.loads(strings.read_text()))
        assert not missing, f"{strings.parent.name}: {sorted(missing)}"


def test_the_icon_is_there():
    assert (ROOT / PAGE["icon"]).read_text().startswith("<svg")
