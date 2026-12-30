# Points de l'objet {o:...} rangé dans extracteur:tmp o : #nether, #end, #sift, #sculk.
scoreboard players set #nether ext.var 0
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites.nether store result score #v ext.var run data get storage extracteur:tmp o.affinites.nether
scoreboard players operation #nether ext.var += #v ext.var
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites_bonus.nether store result score #v ext.var run data get storage extracteur:tmp o.affinites_bonus.nether
scoreboard players operation #nether ext.var += #v ext.var
scoreboard players set #end ext.var 0
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites.end store result score #v ext.var run data get storage extracteur:tmp o.affinites.end
scoreboard players operation #end ext.var += #v ext.var
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites_bonus.end store result score #v ext.var run data get storage extracteur:tmp o.affinites_bonus.end
scoreboard players operation #end ext.var += #v ext.var
scoreboard players set #sift ext.var 0
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites.sift store result score #v ext.var run data get storage extracteur:tmp o.affinites.sift
scoreboard players operation #sift ext.var += #v ext.var
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites_bonus.sift store result score #v ext.var run data get storage extracteur:tmp o.affinites_bonus.sift
scoreboard players operation #sift ext.var += #v ext.var
scoreboard players set #sculk ext.var 0
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites.sculk store result score #v ext.var run data get storage extracteur:tmp o.affinites.sculk
scoreboard players operation #sculk ext.var += #v ext.var
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites_bonus.sculk store result score #v ext.var run data get storage extracteur:tmp o.affinites_bonus.sculk
scoreboard players operation #sculk ext.var += #v ext.var
