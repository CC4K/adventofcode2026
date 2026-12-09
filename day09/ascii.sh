#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" &>/dev/null && pwd)"

# replace rough characters from the input to better looking ascii art
# L -> └
# J -> ┘
# F -> ┌
# 7 -> ┐
# - -> ─
# | -> │
# # -> █

# loop through all txt files in the current directory
for file in "$SCRIPT_DIR"/*.txt; do
    # check if the file exists
    if [[ -f "$file" ]]; then
        # replace characters in the file with sed
        sed -i 's/L/└/g; s/J/┘/g; s/F/┌/g; s/7/┐/g; s/-/─/g; s/|/│/g; s/#/█/g' "$file"
        echo "Processed $(basename "$(dirname "$file")")/$(basename "$file")"
    else
        echo "No .txt files found in $SCRIPT_DIR"
    fi
done

exit 0
