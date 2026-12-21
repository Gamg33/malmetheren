# Live world: loads the settlement area, waits 3 s, then runs lwdemo:map/safezone.
forceload add -48 -144 47 47
schedule function lwdemo:admin/safezone_2 60t replace
say [lwdemo] safe zone: loading the settlement area
