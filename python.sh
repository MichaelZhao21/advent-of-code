#!/bin/bash

if [ $# -ne 1 ]; then
    echo "Usage: $0 <day>" >&2
    exit 1
fi

TEMPLATE="../day.py"
DEST="day$1.py"

if [ -e "$DEST" ]; then
    echo "Error: $DEST already exists" >&2
    exit 1
fi

sed "s/{DAY}/${DAY}/g" "$TEMPLATE" > "$DEST"
