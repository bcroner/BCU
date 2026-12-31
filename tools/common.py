# SPDX-License-Identifier: AGPL-3.0-or-later
import json, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)
