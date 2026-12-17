#!/usr/bin/env bash
# Start the STAGING dedicated server. Never point this at production.
# Expects a NeoForge server already installed in $STAGING_DIR (run the NeoForge installer with --installServer).
set -euo pipefail
. "$(dirname "$0")/common.sh"

[ -d "$STAGING_DIR" ] || die "no staging server at $STAGING_DIR (install NeoForge there first, see ops/README.md)"
[ -x "$STAGING_DIR/run.sh" ] || die "$STAGING_DIR/run.sh missing; run the NeoForge installer with --installServer"
server_running "$STAGING_DIR" && die "staging server already running (pid $(cat "$STAGING_DIR/.lw-server.pid"))"

cd "$STAGING_DIR"
[ -f eula.txt ] || die "eula.txt missing: read https://aka.ms/MinecraftEULA and create it yourself"
echo "-Xms2G -Xmx${SERVER_XMX}" > user_jvm_args.txt
echo $$ > .lw-server.pid
trap 'rm -f .lw-server.pid' EXIT
exec ./run.sh --nogui
