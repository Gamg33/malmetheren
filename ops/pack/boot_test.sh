#!/usr/bin/env bash
# Boot a throwaway dedicated NeoForge server with a given mod set, run a few console commands,
# stop it, boot it a second time (restart persistence), and write a JSON result.
#
# usage: boot_test.sh <server-dir> <mods-source-dir> <result.json> [label]
#   <server-dir>       a NeoForge server already installed (run.sh present); it is used as-is
#   <mods-source-dir>  jars to copy into <server-dir>/mods (may be empty)
# CI only: this writes eula.txt=true for a throwaway test server. Real servers accept the EULA themselves.
set -uo pipefail

SERVER="$1"; MODS_SRC="$2"; RESULT="$3"; LABEL="${4:-boot}"
TIMEOUT="${BOOT_TIMEOUT:-900}"
cd "$SERVER" || exit 2
mkdir -p mods
[ -d "$MODS_SRC" ] && cp -f "$MODS_SRC"/*.jar mods/ 2>/dev/null || true
echo "eula=true" > eula.txt
cat > server.properties <<'EOF'
online-mode=false
allow-flight=true
level-seed=livingworld-ci
view-distance=6
simulation-distance=6
spawn-protection=0
max-tick-time=-1
enable-command-block=true
motd=Living World CI boot test
EOF
echo "-Xms2G -Xmx${SERVER_XMX:-6G}" > user_jvm_args.txt

run_once() {   # $1 = pass name; sets DONE_SECS, STATUS
  local pass="$1" fifo="console.fifo" start now
  rm -f "$fifo" logs/latest.log; mkfifo "$fifo"
  start=$(date +%s)
  exec 3<> "$fifo"          # read-write open never blocks and keeps the pipe alive
  ./run.sh --nogui < "$fifo" > "console-$pass.out" 2>&1 &
  local pid=$!
  STATUS=fail; DONE_SECS=""
  while true; do
    now=$(date +%s)
    if grep -q 'Done (' logs/latest.log 2>/dev/null; then STATUS=pass; DONE_SECS=$((now-start)); break; fi
    if ! kill -0 "$pid" 2>/dev/null; then STATUS=crashed; break; fi
    if [ $((now-start)) -ge "$TIMEOUT" ]; then STATUS=timeout; break; fi
    sleep 3
  done
  if [ "$STATUS" = pass ]; then
    for c in "livingworld version" "livingworld diagnostics" "neoforge tps" "list" "save-all flush"; do
      echo "$c" >&3; sleep 3
    done
    sleep 5
    echo "stop" >&3
  fi
  local waited=0
  while kill -0 "$pid" 2>/dev/null && [ $waited -lt 180 ]; do sleep 2; waited=$((waited+2)); done
  if kill -0 "$pid" 2>/dev/null; then
    kill "$pid"; sleep 10; kill -9 "$pid" 2>/dev/null
    [ "$STATUS" = pass ] && STATUS=hung-on-stop
  fi
  exec 3>&-
  rm -f "$fifo"
  cp logs/latest.log "latest-$pass.log" 2>/dev/null || cp "console-$pass.out" "latest-$pass.log"
}

run_once first; S1=$STATUS; T1=$DONE_SECS
S2=skipped; T2=""
if [ "$S1" = pass ]; then run_once restart; S2=$STATUS; T2=$DONE_SECS; fi

LOG="latest-first.log"
MODCOUNT=$(ls mods/*.jar 2>/dev/null | wc -l)
ERRORS=$(grep -c '/ERROR\]' "$LOG" 2>/dev/null || true)
NOTE=""
if [ "$S1" != pass ]; then
  NOTE=$(grep -m3 -E 'Missing or unsupported mandatory dependencies|Mod .* requires|Exception|Error' "console-first.out" "$LOG" 2>/dev/null | tr '|"\\' '   ' | cut -c1-300 | tr '\n' ' ')
  ls crash-reports/*.txt >/dev/null 2>&1 && NOTE="$NOTE crash report: $(grep -m1 -A2 'Description:' crash-reports/*.txt | tr '\n|"\\' '    ' | cut -c1-300)"
fi
LWOK=$(grep -c 'livingworld' "$LOG" 2>/dev/null || true)
OVERALL=fail
[ "$S1" = pass ] && [ "$S2" = pass ] && OVERALL=pass
cat > "$RESULT" <<EOF
{"label": "$LABEL", "status": "$OVERALL", "firstBoot": "$S1", "restart": "$S2",
 "doneIn": "${T1:-?}s / ${T2:-?}s", "modCount": $MODCOUNT, "errorLines": ${ERRORS:-0},
 "livingworldLogLines": ${LWOK:-0}, "note": "$(echo "$NOTE" | sed 's/[^[:print:]]//g')"}
EOF
cat "$RESULT"
[ "$OVERALL" = pass ]
