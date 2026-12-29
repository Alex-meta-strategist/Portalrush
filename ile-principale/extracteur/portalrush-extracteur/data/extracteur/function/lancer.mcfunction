# Clic droit avec un bâton à carotte : est-ce un extracteur ?
scoreboard players set @s ext.clic 0
execute unless items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{extracteur:1b}] run return 0
execute unless dimension iles:ciel run return run title @s actionbar {"text":"Lance-le sur ton île personnelle","color":"#FFD76A"}
execute unless score @s iles.ile matches 1.. run return run title @s actionbar {"text":"Il te faut une île personnelle","color":"#FFD76A"}
execute unless score @s iles.b matches 1 run return run title @s actionbar {"text":"Le propriétaire ne t'a pas encore laissé construire ici","color":"#FF9080"}
scoreboard players set #main ext.var 0
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{extracteur:1b}] run scoreboard players set #main ext.var 1
execute if score #main ext.var matches 1 run item replace entity @s weapon.mainhand with minecraft:air
execute if score #main ext.var matches 0 run item replace entity @s weapon.offhand with minecraft:air
function extracteur:lancer/orienter
execute anchored eyes positioned ^ ^ ^.4 run summon minecraft:marker ~ ~ ~ {Tags:["ext.a"]}
execute anchored eyes positioned ^ ^ ^1.4 run summon minecraft:marker ~ ~ ~ {Tags:["ext.b"]}
data modify storage extracteur:tmp j set value {}
data modify storage extracteur:tmp j.x set from entity @n[type=minecraft:marker,tag=ext.a] Pos[0]
execute store result score #a ext.var run data get entity @n[type=minecraft:marker,tag=ext.a] Pos[0] 1000
execute store result score #b ext.var run data get entity @n[type=minecraft:marker,tag=ext.b] Pos[0] 1000
scoreboard players operation #b ext.var -= #a ext.var
execute store result storage extracteur:tmp j.mx double 0.0006 run scoreboard players get #b ext.var
data modify storage extracteur:tmp j.y set from entity @n[type=minecraft:marker,tag=ext.a] Pos[1]
execute store result score #a ext.var run data get entity @n[type=minecraft:marker,tag=ext.a] Pos[1] 1000
execute store result score #b ext.var run data get entity @n[type=minecraft:marker,tag=ext.b] Pos[1] 1000
scoreboard players operation #b ext.var -= #a ext.var
scoreboard players add #b ext.var 250
execute store result storage extracteur:tmp j.my double 0.0006 run scoreboard players get #b ext.var
data modify storage extracteur:tmp j.z set from entity @n[type=minecraft:marker,tag=ext.a] Pos[2]
execute store result score #a ext.var run data get entity @n[type=minecraft:marker,tag=ext.a] Pos[2] 1000
execute store result score #b ext.var run data get entity @n[type=minecraft:marker,tag=ext.b] Pos[2] 1000
scoreboard players operation #b ext.var -= #a ext.var
execute store result storage extracteur:tmp j.mz double 0.0006 run scoreboard players get #b ext.var
kill @e[type=minecraft:marker,tag=ext.a,distance=..4]
kill @e[type=minecraft:marker,tag=ext.b,distance=..4]
function extracteur:lancer/jeter with storage extracteur:tmp j
scoreboard players operation @n[type=minecraft:item,tag=ext.neuf] ext.qui = @s iles.id
scoreboard players operation @n[type=minecraft:item,tag=ext.neuf] ext.dir = #dir ext.var
tag @e[type=minecraft:item,tag=ext.neuf,distance=..8] remove ext.neuf
playsound minecraft:entity.snowball.throw master @s ~ ~ ~ 1 0.6
