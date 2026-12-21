# Moves the mob below the world and removes it there: no loot or XP on the grounds, and gone at once even
# in a chunk that is not ticking (where void damage would never happen).
tp @s ~ -200 ~
kill @s
