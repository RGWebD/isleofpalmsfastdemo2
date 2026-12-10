#!/usr/bin/env bash
# publish.sh "commit message": push ./site to RGWebD/<REPO> on GitHub Pages, verify live, back up to the bot store.
# Never overwrites an existing repo on first publish: if RGWebD/<REPO> exists and isn't ours (no .rgwebd-demo marker), it stops.
set -euo pipefail
REPO=$(python3 -c "import facts;print(facts.REPO)"); MSG=${1:-update}; STORE=${STORE:-/cursor/stores/store-aad22d64-2db5-4c6d-adc6-a6762cc3c737}
touch site/.nojekyll site/.rgwebd-demo
if [ ! -d deploy/.git ]; then
  if gh repo view "RGWebD/$REPO" >/dev/null 2>&1; then
    gh api "repos/RGWebD/$REPO/contents/.rgwebd-demo" >/dev/null 2>&1 || { echo "RGWebD/$REPO already exists and is not this demo. Pick another REPO name (e.g. ${REPO}2)."; exit 1; }
    git clone -q "https://github.com/RGWebD/$REPO.git" deploy
  else
    gh repo create "RGWebD/$REPO" --public -d "Website design preview by RGWebD" >/dev/null; mkdir -p deploy; git -C deploy init -q -b main
    git -C deploy remote add origin "https://github.com/RGWebD/$REPO.git"
  fi
fi
find deploy -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a site/. deploy/; mkdir -p deploy/_generator/src deploy/_generator/tools
cp facts.py kit.py build.py deploy/_generator/; cp src/* deploy/_generator/src/; cp tools/*.py tools/*.sh deploy/_generator/tools/
cd deploy && git add -A && git -c user.name=RGWebD -c user.email=RGWebD@users.noreply.github.com commit -qm "$MSG" && git push -q -u origin HEAD:main && cd ..
gh api -X POST "repos/RGWebD/$REPO/pages" -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1 || true
URL="https://rgwebd.github.io/$REPO/"; SHA=$(git -C deploy rev-parse --short HEAD)
for i in $(seq 1 40); do
  if curl -fsS "$URL?v=$SHA" 2>/dev/null | grep -q "noindex"; then echo "LIVE $URL ($SHA)"; break; fi; sleep 6
done
mkdir -p "$STORE" && tar czf "$STORE/$REPO-generator-$(date +%F).tgz" --exclude=deploy --exclude=site --exclude=qa --exclude=raw . && echo "backup $STORE/$REPO-generator-$(date +%F).tgz"
