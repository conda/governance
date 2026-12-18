# /// script
# dependencies = [
#   "requests",
#   "ruamel.yaml",
#   "pydantic>=2,<3",
#   "email-validator",
# ]
# ///
import sys
from pathlib import Path

from ruamel.yaml import YAML
from schemas import CondaSubTeam

TEAM_KEY_ORDER = list(CondaSubTeam.model_fields.keys())

yaml = YAML(typ="rt")
yaml.preserve_quotes = True
yaml.width = 10000
yaml.indent(mapping=2, sequence=4, offset=2)

for path in sys.argv[1:]:
    path = Path(path)
    with open(path) as f:
        data = yaml.load(f)

    # NOTE: We use reversed pop + insert to preserve comments
    if path.name.startswith("__"):
        for key in sorted(data.keys(), reverse=True):
            val = data.pop(key, None)
            if hasattr(val, "keys"):
                for subkey in sorted(val.keys(), reverse=True):
                    subval = val.pop(subkey, None)
                    val.insert(0, subkey, subval)
            data.insert(0, key, val)
    else:
        for key in reversed(TEAM_KEY_ORDER):
            # .pop() removes the key/value but RETAINS the comment in 'ca'
            val = data.pop(key, None)
            if key in ("dissolved", "membership") and not val:
                continue  # optional keys, only kept when set
            data.insert(0, key, val)

        for key in "members", "emeritus":
            if members := data.get(key):
                for key in sorted(members.keys(), reverse=True, key=str.lower):
                    val = members.pop(key, None)
                    members.insert(0, key, val)

        if "resources" in data:
            for key in reversed(("teams", "repos", "repos_in", "orgs", "other")):
                if key in ("repos_in", "orgs") and key not in data["resources"]:
                    continue  # optional key, don't add it if missing
                val = data["resources"].pop(key, None)
                data["resources"].insert(0, key, val)
                if key != "other" and isinstance(val, list):
                    val.sort()

    with open(path, "w") as f:
        yaml.dump(data, f)
