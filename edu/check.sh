#!/bin/bash
# Everything about one course, at the same time: exercises in both languages and the code examples.  bash edu/check.sh python [example file part]
cd "$(dirname "$0")"; (python -X utf8 test.py "$1" | sed 's/^/en: /') & (python -X utf8 test.py sv "$1" | sed 's/^/sv: /') & [ "$1" = python ] && python -X utf8 examples.py ${2:-python} & wait
