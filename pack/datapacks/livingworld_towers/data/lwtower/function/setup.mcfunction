# Run once as an operator: builds the tower test range at x=300 and keeps its chunks loaded.
forceload add 270 -64 330 60
schedule function lwtower:range/build 40t replace
say [lwtower] setup: range chunks loading, building in 2 seconds
