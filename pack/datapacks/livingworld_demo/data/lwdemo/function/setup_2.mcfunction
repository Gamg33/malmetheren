# Settlement mode carves the plateau first and continues in setup_build; flat worlds build right away.
execute if score #terrain lwd.data matches 1 run say [lwdemo] setup: carving the settlement plateau
execute if score #terrain lwd.data matches 1 run return run function lwdemo:map/terrain/row_0
function lwdemo:setup_build
