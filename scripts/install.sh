#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST_DIR="${HOME}/.codex/pets/orimeowmeow"

mkdir -p "${DEST_DIR}"
cp "${ROOT_DIR}/pet.json" "${DEST_DIR}/pet.json"
cp "${ROOT_DIR}/spritesheet.webp" "${DEST_DIR}/spritesheet.webp"
cp "${ROOT_DIR}/preview.webp" "${DEST_DIR}/preview.webp"

echo "Installed OriMeowMeow to ${DEST_DIR}"

