execute unless entity @e[type=minecraft:item_display,tag=coffres.icone,distance=..2] unless data block ~ ~ ~ lock run return 0
kill @e[type=minecraft:item_display,tag=coffres.icone,distance=..2]
data remove block ~ ~ ~ lock
data remove block ~ ~ ~ CustomName
playsound minecraft:block.trial_spawner.open_shutter block @a[distance=..40] ~ ~ ~ 1.5 1.2
playsound minecraft:block.chest.locked block @a[distance=..40] ~ ~ ~ 1 1.6
particle minecraft:wax_on ~ ~1 ~ 0.35 0.35 0.35 0 14
