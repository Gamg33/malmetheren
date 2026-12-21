#!/bin/bash
# Checks a placed Starlight Cinema (origin X Y Z = template origin) on the running atm10a-server container.
X=$1; Y=$2; Z=$3
rc() { docker exec atm10a-server rcon-cli "$@"; }
fail=0
check() {  # name, command, expected substring
  out=$(rc "$2")
  if grep -q -- "$3" <<< "$out"; then echo "PASS $1"; else echo "FAIL $1: $out"; fail=1; fi
}
check "screen block" "execute if block $((X+4)) $((Y+4)) $((Z+1)) minecraft:white_concrete" "Test passed"
check "seat row" "execute if block $((X+4)) $((Y+1)) $((Z+8)) minecraft:crimson_stairs" "Test passed"
check "marquee" "execute if block $((X+7)) $((Y+8)) $((Z+33)) minecraft:gold_block" "Test passed"
PX=$((X+12)); PY=$((Y+8)); PZ=$((Z+27))
check "projector block" "execute if block $PX $PY $PZ waterframes:projector[facing=north]" "Test passed"
check "projection distance" "data get block $PX $PY $PZ projection_distance" "25.9"
check "picture width" "data get block $PX $PY $PZ max_x" "9.0"
check "sound range" "data get block $PX $PY $PZ volume_max_range" "has the following block data"
echo "projector data: $(rc data get block $PX $PY $PZ)"
exit $fail
