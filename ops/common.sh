# Shared settings for ops scripts. Override any of these in ops/local.env (git-ignored via *.env).
# shellcheck shell=bash
OPS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$OPS_DIR/.." && pwd)"
STAGING_DIR="${STAGING_DIR:-$REPO_ROOT/staging/server}"
BACKUP_DIR="${BACKUP_DIR:-$REPO_ROOT/backups}"
JAVA_BIN="${JAVA_BIN:-java}"
SERVER_XMX="${SERVER_XMX:-8G}"
# shellcheck disable=SC1091
[ -f "$OPS_DIR/local.env" ] && . "$OPS_DIR/local.env"

die() { echo "error: $*" >&2; exit 1; }

server_running() {
  # NeoForge holds session.lock while a world is open. A fresh lock owner is the best cheap signal we have.
  [ -f "$1/.lw-server.pid" ] && kill -0 "$(cat "$1/.lw-server.pid")" 2>/dev/null
}
