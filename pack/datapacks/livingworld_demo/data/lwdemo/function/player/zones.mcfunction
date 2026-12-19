# Inside the hall players are in adventure mode (look, click, no griefing); outside survival.
execute as @a[gamemode=survival,x=-17,y=-64,z=-31,dx=34,dy=20,dz=62] run gamemode adventure @s
execute as @a[gamemode=adventure] unless entity @s[x=-17,y=-64,z=-31,dx=34,dy=20,dz=62] run gamemode survival @s
