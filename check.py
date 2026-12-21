"""Check public metadata and the bundled tutorial offline."""
import json
import re
import urllib.parse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def check(catalog):
    if (not isinstance(catalog, dict) or set(catalog) != {"schema", "modules"}
            or type(catalog["schema"]) is not int or catalog["schema"] != 1
            or not isinstance(catalog["modules"], list) or len(catalog["modules"]) > 100):
        raise ValueError("Expected schema 1 and up to 100 modules")
    seen = set()
    for i, m in enumerate(catalog["modules"], 1):
        if (not isinstance(m, dict) or set(m) != {"id", "name", "url", "sha256"}
                or not all(isinstance(s, str) for s in m.values())):
            raise ValueError(f"Entry {i} needs id, name, url and sha256 strings")
        u = urllib.parse.urlsplit(m["url"])
        if (not re.fullmatch(r"[a-z][a-z0-9]*(?:[.-][a-z0-9]+){1,12}", m["id"])
                or m["id"] == "manager.json" or m["id"] in seen or len(m["id"]) > 80
                or not 0 < len(m["name"]) <= 80 or not m["name"].isprintable() or not m["name"].strip()
                or not re.fullmatch("[0-9a-f]{64}", m["sha256"])
                or u.scheme != "https" or not u.hostname or "." not in u.hostname or u.hostname.endswith(".local")
                or u.username is not None or u.fragment or u.port not in (None, 443)
                or len(m["url"]) > 2048 or re.search(r"[\s\\]", m["url"])):
            raise ValueError(f"Invalid or duplicate entry {i}")
        seen.add(m["id"])


if __name__ == "__main__":
    raw = (ROOT / "catalog.json").read_bytes()
    if len(raw) > 512 * 1024:
        raise ValueError("Catalog exceeds BariStore's download limit")
    check(json.loads(raw, object_pairs_hook=unique))
    sample = ROOT / "examples" / "labels"
    source = (sample / "module.json").read_bytes()
    json.loads(source, object_pairs_hook=unique)
    with zipfile.ZipFile(sample / "Labels.bsm") as z:
        if (z.namelist() != ["module.json"] or z.getinfo("module.json").file_size != len(source)
                or z.read("module.json") != source):
            raise ValueError("Rebuild the example from its source")
    print("Catalog and tutorial checked.")
