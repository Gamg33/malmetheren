# Bounty: Marks per hostile kill, and progress for Prove Yourself.
execute as @a[scores={lwd.k_zombie=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_zombie
execute as @a[scores={lwd.k_zombie=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_zombie
execute as @a[scores={lwd.k_zombie=1..}] run scoreboard players set #pay lwd.data 2
execute as @a[scores={lwd.k_zombie=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_zombie=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_zombie=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_zombie=1..}] lwd.k_zombie 0
execute as @a[scores={lwd.k_husk=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_husk
execute as @a[scores={lwd.k_husk=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_husk
execute as @a[scores={lwd.k_husk=1..}] run scoreboard players set #pay lwd.data 2
execute as @a[scores={lwd.k_husk=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_husk=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_husk=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_husk=1..}] lwd.k_husk 0
execute as @a[scores={lwd.k_drowned=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_drowned
execute as @a[scores={lwd.k_drowned=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_drowned
execute as @a[scores={lwd.k_drowned=1..}] run scoreboard players set #pay lwd.data 2
execute as @a[scores={lwd.k_drowned=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_drowned=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_drowned=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_drowned=1..}] lwd.k_drowned 0
execute as @a[scores={lwd.k_skeleton=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_skeleton
execute as @a[scores={lwd.k_skeleton=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_skeleton
execute as @a[scores={lwd.k_skeleton=1..}] run scoreboard players set #pay lwd.data 2
execute as @a[scores={lwd.k_skeleton=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_skeleton=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_skeleton=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_skeleton=1..}] lwd.k_skeleton 0
execute as @a[scores={lwd.k_stray=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_stray
execute as @a[scores={lwd.k_stray=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_stray
execute as @a[scores={lwd.k_stray=1..}] run scoreboard players set #pay lwd.data 2
execute as @a[scores={lwd.k_stray=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_stray=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_stray=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_stray=1..}] lwd.k_stray 0
execute as @a[scores={lwd.k_spider=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_spider
execute as @a[scores={lwd.k_spider=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_spider
execute as @a[scores={lwd.k_spider=1..}] run scoreboard players set #pay lwd.data 2
execute as @a[scores={lwd.k_spider=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_spider=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_spider=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_spider=1..}] lwd.k_spider 0
execute as @a[scores={lwd.k_creeper=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_creeper
execute as @a[scores={lwd.k_creeper=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_creeper
execute as @a[scores={lwd.k_creeper=1..}] run scoreboard players set #pay lwd.data 3
execute as @a[scores={lwd.k_creeper=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_creeper=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_creeper=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_creeper=1..}] lwd.k_creeper 0
execute as @a[scores={lwd.k_vindicator=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_vindicator
execute as @a[scores={lwd.k_vindicator=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_vindicator
execute as @a[scores={lwd.k_vindicator=1..}] run scoreboard players set #pay lwd.data 4
execute as @a[scores={lwd.k_vindicator=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_vindicator=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_vindicator=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_vindicator=1..}] lwd.k_vindicator 0
execute as @a[scores={lwd.k_pillager=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_pillager
execute as @a[scores={lwd.k_pillager=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_pillager
execute as @a[scores={lwd.k_pillager=1..}] run scoreboard players set #pay lwd.data 3
execute as @a[scores={lwd.k_pillager=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_pillager=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_pillager=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_pillager=1..}] lwd.k_pillager 0
execute as @a[scores={lwd.k_witch=1..}] run scoreboard players operation @s lwd.kills += @s lwd.k_witch
execute as @a[scores={lwd.k_witch=1..}] run scoreboard players operation @s lwd.tmp = @s lwd.k_witch
execute as @a[scores={lwd.k_witch=1..}] run scoreboard players set #pay lwd.data 3
execute as @a[scores={lwd.k_witch=1..}] run scoreboard players operation @s lwd.tmp *= #pay lwd.data
execute as @a[scores={lwd.k_witch=1..}] run scoreboard players operation @s lwd.marks += @s lwd.tmp
execute as @a[scores={lwd.k_witch=1..}] run title @s actionbar ["",{"text":"Bounty: +","color":"gold"},{"score":{"name":"@s","objective":"lwd.tmp"},"color":"gold"},{"text":" Marks","color":"gold"}]
scoreboard players set @a[scores={lwd.k_witch=1..}] lwd.k_witch 0
execute as @a[scores={lwd.kills=5..,lwd.q5=0}] run function lwdemo:quest/complete/5
