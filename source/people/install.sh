#!/bin/bash
# bash install.sh <site folder>: made for artifact version 1798612856-2d77
set -e; H=$(cd "$(dirname "$0")"; pwd); python3 "$H/patch_people.py" "$1"; cp "$H"/files/*.js "$1/"; cp "$H/files/models/people.json" "$1/models/"; mkdir -p "$1/tex/people"; cp "$H"/files/tex/people/*.webp "$1/tex/people/"
