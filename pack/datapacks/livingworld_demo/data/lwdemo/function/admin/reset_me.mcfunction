# Run as a player (op) to replay onboarding from scratch.
tag @s remove lwd.c.fighter
tag @s remove lwd.c.wizard
tag @s remove lwd.c.cleric
tag @s remove lwd.c.rogue
tag @s remove lwd.c.barbarian
tag @s remove lwd.c.bard
tag @s remove lwd.c.druid
tag @s remove lwd.c.monk
tag @s remove lwd.c.paladin
tag @s remove lwd.c.ranger
tag @s remove lwd.c.sorcerer
tag @s remove lwd.c.warlock
attribute @s minecraft:generic.armor modifier remove lwdemo:class_passive
attribute @s minecraft:generic.attack_speed modifier remove lwdemo:class_passive
attribute @s minecraft:generic.max_health modifier remove lwdemo:class_passive
attribute @s minecraft:generic.movement_speed modifier remove lwdemo:class_passive
clear @s minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b}]
advancement revoke @s from lwdemo:root
tag @s remove lwd.joined
