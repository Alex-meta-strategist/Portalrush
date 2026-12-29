execute unless block ~ ~ ~ minecraft:chest run return 0
scoreboard players operation #libre coffres.var = #tout coffres.var
$execute if score #$(k).p34 gloutonnoir.etat matches 2 run scoreboard players set #libre coffres.var 1
execute if score #libre coffres.var matches 1.. run return run function coffres:ouvrir
execute unless data block ~ ~ ~ lock run data merge block ~ ~ ~ {lock:{items:"minecraft:command_block"},CustomName:{text:"Gardé par Digérouille : coffre"}}
execute unless entity @e[type=minecraft:item_display,tag=coffres.icone,distance=..2] run function coffres:poser {icone:"digerouille"}
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=gardes.poste,distance=0..,scores={gardes.poste=34,moteur.mort=0}] at @s if entity @a[distance=..32] run function coffres:signe
