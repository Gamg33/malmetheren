# 1 if building/selling is allowed now: outside a trial, or during its build phase.
execute unless score #trial lwd.data matches 1 run return 1
execute if score #phase lwd.data matches 1 run return 1
return 0
