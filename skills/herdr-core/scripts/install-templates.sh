#!/usr/bin/env bash
set -euo pipefail

templates="$(cd "$(dirname "$0")/../assets/templates" && pwd)"
dest="${XDG_CONFIG_HOME:-$HOME/.config}/herdr-core/templates"
shopt -s nullglob
files=("$templates"/*.md)
if (( ${#files[@]} == 0 )); then
    echo "Nenhum template encontrado em $templates." >&2
    exit 1
fi

# Verifique todos os destinos antes de criar o primeiro link.
mkdir -p "$dest"
for file in "${files[@]}"; do
    link="$dest/${file##*/}"
    if [[ (-e "$link" || -L "$link") && ! "$link" -ef "$file" ]]; then
        echo "Conflito em $link. Nenhum link foi alterado." >&2
        exit 1
    fi
done

for file in "${files[@]}"; do
    link="$dest/${file##*/}"
    [[ "$link" -ef "$file" ]] || ln -s "$file" "$link"
done
echo "Templates vinculados em $dest"
