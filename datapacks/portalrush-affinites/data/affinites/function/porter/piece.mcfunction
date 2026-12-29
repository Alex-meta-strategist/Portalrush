# Ajoute les points d'un objet : son affinité emblématique, puis son bonus tiré au hasard.   Argument : ou (sa place dans les données du joueur)
$data modify storage affinites:tmp o set from entity @s $(ou).components."minecraft:custom_data"
execute if data storage affinites:tmp o.affinites.nether store result score #v affinites.var run data get storage affinites:tmp o.affinites.nether
execute if data storage affinites:tmp o.affinites.nether run scoreboard players operation #nether affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites.end store result score #v affinites.var run data get storage affinites:tmp o.affinites.end
execute if data storage affinites:tmp o.affinites.end run scoreboard players operation #end affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites.sift store result score #v affinites.var run data get storage affinites:tmp o.affinites.sift
execute if data storage affinites:tmp o.affinites.sift run scoreboard players operation #sift affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites.sculk store result score #v affinites.var run data get storage affinites:tmp o.affinites.sculk
execute if data storage affinites:tmp o.affinites.sculk run scoreboard players operation #sculk affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites_bonus.nether store result score #v affinites.var run data get storage affinites:tmp o.affinites_bonus.nether
execute if data storage affinites:tmp o.affinites_bonus.nether run scoreboard players operation #nether affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites_bonus.end store result score #v affinites.var run data get storage affinites:tmp o.affinites_bonus.end
execute if data storage affinites:tmp o.affinites_bonus.end run scoreboard players operation #end affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites_bonus.sift store result score #v affinites.var run data get storage affinites:tmp o.affinites_bonus.sift
execute if data storage affinites:tmp o.affinites_bonus.sift run scoreboard players operation #sift affinites.var += #v affinites.var
execute if data storage affinites:tmp o.affinites_bonus.sculk store result score #v affinites.var run data get storage affinites:tmp o.affinites_bonus.sculk
execute if data storage affinites:tmp o.affinites_bonus.sculk run scoreboard players operation #sculk affinites.var += #v affinites.var
