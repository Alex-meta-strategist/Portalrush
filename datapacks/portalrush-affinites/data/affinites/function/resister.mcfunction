# Un monstre touche ce joueur (étiquette #moteur:resister). #degats (x 100) se partage : la part physique passe par l'armure, la part élémentaire par l'affinité.
scoreboard players operation #physique affinites.var = #degats moteur.var
scoreboard players operation #element affinites.var = #degats moteur.var
execute store result score #part affinites.var run data get storage moteur:coup c.magie
scoreboard players operation #element affinites.var *= #part affinites.var
scoreboard players operation #element affinites.var /= #100 affinites.var
scoreboard players operation #physique affinites.var -= #element affinites.var
# un point d'armure de Minecraft vaut 5 points d'armure, un point de robustesse en vaut 2
execute store result score #resistance affinites.var run attribute @s minecraft:armor get
scoreboard players operation #resistance affinites.var *= #5 affinites.var
execute store result score #v affinites.var run attribute @s minecraft:armor_toughness get
scoreboard players operation #v affinites.var *= #2 affinites.var
scoreboard players operation #resistance affinites.var += #v affinites.var
function affinites:formule
scoreboard players operation #physique affinites.var *= #facteur affinites.var
scoreboard players operation #physique affinites.var /= #1000 affinites.var
execute unless data storage moteur:coup c{element:""} run function affinites:resister/element with storage moteur:coup c
scoreboard players operation #physique affinites.var += #element affinites.var
scoreboard players operation #degats moteur.var = #physique affinites.var
data modify storage moteur:coup c.genre set value "affinites:coup"
