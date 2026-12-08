#!/bin/sh
set -e

if [ "$#" -ne 3 ]; then
    echo "Usage: ./run.sh register_a.csv register_b.csv matches.csv"
    exit 1
fi

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
cd "$SCRIPT_DIR"

python3 -m src.main "$1" "$2" "$3"