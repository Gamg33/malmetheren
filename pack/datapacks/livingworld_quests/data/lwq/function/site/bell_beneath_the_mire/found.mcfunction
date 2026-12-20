tag @s add lwq.in.bell_beneath_the_mire
heracles dummy lw.discover.bell_beneath_the_mire
execute unless entity @s[tag=lwq.seen.bell_beneath_the_mire] run title @s subtitle {"text":"The Hollow","color":"gray"}
execute unless entity @s[tag=lwq.seen.bell_beneath_the_mire] run title @s title {"text":"The Bell Beneath the Mire","color":"gold"}
execute unless entity @s[tag=lwq.seen.bell_beneath_the_mire] run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.2
tag @s add lwq.seen.bell_beneath_the_mire
