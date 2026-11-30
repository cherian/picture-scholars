#!/bin/bash
# Build, check, and deploy the public site. Usage: ./deploy-web.sh [--dry-run] [--production]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
target=$(cat "$HERE/web-target")
dry_run=false

for arg in "$@"; do
  case "$arg" in
    --dry-run|-n) dry_run=true ;;
    --production) target=production ;;
    *) echo "deploy-web.sh only accepts --dry-run (-n) and --production" >&2; exit 2 ;;
  esac
done
case "$target" in
  preview) branch=preview ;;
  production) branch=main ;;
  *) echo "Refusing: web-target must contain preview or production (got $target)" >&2; exit 2 ;;
esac

python3 "$HERE/build-web.py"
python3 "$HERE/check-web.py"
if "$dry_run"; then
  printf 'Dry run: would deploy %s to picture-scholars, branch %s.\n' "$HERE/web" "$branch"
else
  # Use Wrangler's OAuth session even when the shell has stale API tokens.
  env -u CLOUDFLARE_API_TOKEN -u CF_API_TOKEN wrangler pages deploy "$HERE/web" --project-name picture-scholars --branch "$branch"
fi
