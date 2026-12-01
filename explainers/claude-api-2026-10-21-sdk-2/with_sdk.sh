#!/bin/sh
# Run a script with the latest release of one Anthropic SDK major, in its own venv in this folder.
# Usage: sh with_sdk.sh <major> <script>    for example: sh with_sdk.sh 1 app_v1.py
set -e
major="$1"
venv=".sdk$major"
python -m venv "$venv"
"$venv/bin/python" -m pip install -qq --disable-pip-version-check --no-cache-dir \
    "anthropic>=$major,<$((major + 1))"
exec "$venv/bin/python" "$2"
