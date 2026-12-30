#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

echo "Enter the name of your study"
read -r study

if [[ -z "${study// /}" || "$study" == */* || "$study" == "." || "$study" == ".." ]]; then
    echo "Please enter a valid study name." >&2
    exit 1
fi

destination="studies/${study// /_}"
mkdir -p studies
mkdir -- "$destination"
cp -- RiskStudy.ipynb "$destination/RiskStudy.ipynb"

echo "A new risk study has been created in $destination"
