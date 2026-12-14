"""What display says to people (--check, --install, --setup, a tool it lacks, a picture it cannot draw) in the
installation's language: locale/<language>.json, through the engine's text.for_plugin (plugin.json uses "text").

Without an engine that has it (an older one, or bin/display run on its own) the words are the plugin's own language,
zh-TW, read from locale/zh-TW.json the same way. What only Claude reads (--for-bot, notes on the input) stays as it is.
Nothing here raises: saying a thing must not fail because the engine or a table cannot be read."""
import json
import os
import shutil
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OWN = "zh-TW"  # plugin.json "language"
_words = []


def engine_dir():
    """The engine's folder: the one `altention` on PATH belongs to, else $ALT_ROOT/engine (~/altention/engine)."""
    found = shutil.which("altention")
    if found:
        return os.path.dirname(os.path.dirname(os.path.realpath(found)))
    return os.path.join(os.path.expanduser(os.environ.get("ALT_ROOT") or "~/altention"), "engine")


class Own:
    """The plugin's own words, for when there is no engine to ask: t() and items() as the engine's."""

    def __init__(self):
        try:
            with open(os.path.join(ROOT, "locale", OWN + ".json"), encoding="utf-8") as f:
                self.table = json.load(f)
            if not isinstance(self.table, dict):
                raise ValueError("not an object")
        except (OSError, ValueError) as e:
            sys.stderr.write("display: locale/%s.json cannot be read (%s)\n" % (OWN, e))
            self.table = {}

    def t(self, key, **fields):
        said = self.table.get(key)
        said = said if isinstance(said, str) and said else key
        try:
            return said.format(**fields) if fields else said
        except (KeyError, IndexError, ValueError):
            return said

    def items(self, things):
        return "、".join(str(x) for x in things)


def words():
    if not _words:
        got = None
        engine = engine_dir()
        if os.path.isfile(os.path.join(engine, "altention", "text.py")):
            try:
                if engine not in sys.path:
                    sys.path.append(engine)  # after ours: nothing of the engine's shadows display's own modules
                from altention import text
                if hasattr(text, "for_plugin"):
                    got = text.for_plugin("display", ROOT)
            except Exception as e:  # an engine that cannot be loaded: the plugin's own words
                sys.stderr.write("display: the engine's words not used (%s: %s)\n" % (type(e).__name__, e))
        _words.append(got or Own())
    return _words[0]


def own_only():
    """From now on the plugin's own words, whatever the installation says (tests)."""
    _words[:] = [Own()]


def t(key, **fields):
    return words().t(key, **fields)


def items(things):
    things = list(things)
    try:
        return words().items(list(things))
    except Exception:
        return "、".join(str(x) for x in things)


def pad(said, width):
    """`said` filled with spaces to `width` columns as a terminal shows it (Chinese and Japanese take two)."""
    shown = sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in said)
    return said + " " * max(0, width - shown)
