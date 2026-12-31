#!/bin/bash
# bash pack.sh <site> <previous upload folder> <new upload folder>: builds the site and adds the older a/ files, so pages that are still open keep working
set -e; cd "$(dirname "$0")"; O=$(mktemp -d); node build.mjs "$1" $O; test ! -e "$3"; cp -r $O "$3"; cp -r --update=none "$2"/a/. "$3"/a/; cp "$2"/cars.html "$2"/_redirects "$3"/ 2>/dev/null || cp "$2"/cars.html "$3"/; rm -rf $O
