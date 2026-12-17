#!/bin/sh
# Assemble runtime files in a fresh directory. Never write into a live profile.
set -eu
cd "$(dirname "$0")/.."
out=$(mktemp -d "${TMPDIR:-/tmp}/agent-toolkit.XXXXXXXX")
mkdir "$out/skills"
cp instructions/AGENTS.md "$out/AGENTS.md"
for entry in skills/*/SKILL.md; do
    source_dir=${entry%/*}
    target="$out/$source_dir"
    mkdir "$target"
    cp "$entry" "$target/"
    for resource in agents references scripts assets LICENSE; do
        if [ -e "$source_dir/$resource" ]; then
            cp -R "$source_dir/$resource" "$target/"
        fi
    done
done
printf '%s\n' "$out"
