#!/bin/bash
# Publish the web first, then mirror the kid-only site. Usage: ./push.sh [--dry-run]
# The web target comes from web-target; publishing it requires a logged-in Wrangler.

set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd) || exit 1
cd "$HERE" || exit 1
dry_run=false
for arg in "$@"; do
  case "$arg" in
    --dry-run|-n) dry_run=true ;;
    *) echo "push.sh only accepts --dry-run (-n)" >&2; exit 2 ;;
  esac
done

publish_kid() {
  local DEST
  if [[ -n "${PUSH_DEST:-}" ]]; then
    DEST="$PUSH_DEST"  # Explicit override for local transport tests.
  else
    local config="$HERE/../private/config.env"
    local HER_MAC=""
    if [[ ! -f "$config" ]]; then
      echo "Set HER_MAC in private/config.env before publishing the kid site." >&2
      return 2
    fi
    # This ignored file holds the account and host for the kid's Mac.
    source "$config" || { echo "Could not read private/config.env." >&2; return 2; }
    if [[ -z "$HER_MAC" ]]; then
      echo "Set HER_MAC in private/config.env before publishing the kid site." >&2
      return 2
    fi
    DEST="$HER_MAC:/Users/Shared/School/"
  fi
  # --delete only ever runs on a folder named School.
  case "$DEST" in
    */School/) ;;
    *) echo "Refusing: destination must end in /School/ (got $DEST)" >&2; return 2 ;;
  esac
  python3 "$HERE/build-kid.py" || { echo "Kid build failed; mirror skipped." >&2; return 1; }
  python3 "$HERE/check-out.py" || { echo "Kid check failed; mirror skipped." >&2; return 1; }
  # --delete removes chapters no longer ready; the marker stays here. Bounded
  # transport waits also cover a reachable Mac whose transfer stops responding.
  rsync -rtpv --delete --exclude .kid-build --chmod=D755,F644 --timeout=60 \
    -e "python3 \"$HERE/rsync-ssh.py\" -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4" \
    "$@" -- "$HERE/out/" "$DEST"
}

# Each target has its own build/check guard. A failure must not skip the other.
status=0
if "$HERE/deploy-web.sh" "$@"; then
  echo "Web step succeeded."
else
  echo "Web publish failed." >&2
  status=1
fi
if publish_kid "$@"; then
  echo "Kid step succeeded."
else
  echo "Kid publish failed." >&2
  status=1
fi
if "$dry_run"; then echo "Dry run only: nothing was sent."; fi
exit "$status"
