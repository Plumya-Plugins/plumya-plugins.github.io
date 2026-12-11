#!/bin/bash
# Kullanım: ./yayinla.sh "commit mesajı"
# Derler, commitler, pushlar. Discord duyurusunu GitHub Actions kendisi gönderir.
set -e
cd "$(dirname "$0")"
python3 build.py | tail -1
git add -A
git commit -m "${1:-Wiki guncellendi}" || true
git push
