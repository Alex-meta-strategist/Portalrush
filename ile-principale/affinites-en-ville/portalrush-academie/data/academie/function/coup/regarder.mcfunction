# Une arme qui enflamme cacherait le mannequin derrière les flammes.
execute unless data entity @s {Fire:0s} run data modify entity @s Fire set value 0s
execute store result score #v academie.var run data get entity @s Health 100
execute if score #v academie.var matches 102400.. run return 0
scoreboard players set #base affinites.var 102400
scoreboard players operation #base affinites.var -= #v academie.var
data modify entity @s Health set value 1024f
scoreboard players set #nether affinites.var 0
scoreboard players set #end affinites.var 0
scoreboard players set #sift affinites.var 0
scoreboard players set #sculk affinites.var 0
scoreboard players set #m_nether affinites.var 0
scoreboard players set #m_end affinites.var 0
scoreboard players set #m_sift affinites.var 0
scoreboard players set #m_sculk affinites.var 0
execute if entity @s[tag=academie.nether] run scoreboard players set #m_nether affinites.var 25
execute if entity @s[tag=academie.end] run scoreboard players set #m_end affinites.var 25
execute if entity @s[tag=academie.sift] run scoreboard players set #m_sift affinites.var 25
execute if entity @s[tag=academie.sculk] run scoreboard players set #m_sculk affinites.var 25
execute on attacker if entity @s[type=minecraft:player] run function affinites:porter/compter
function affinites:coup/calculer
# Une décimale, avec une virgule.
scoreboard players set #n academie.var 5
scoreboard players operation #n academie.var += #base affinites.var
scoreboard players operation #n academie.var /= #dix academie.var
scoreboard players operation #u academie.var = #n academie.var
scoreboard players operation #u academie.var %= #dix academie.var
scoreboard players operation #n academie.var /= #dix academie.var
execute store result storage academie:tmp c.arme int 1 run scoreboard players get #n academie.var
execute store result storage academie:tmp c.arme_d int 1 run scoreboard players get #u academie.var
scoreboard players set #n academie.var 5
scoreboard players operation #n academie.var += #bonus affinites.var
scoreboard players operation #n academie.var /= #dix academie.var
scoreboard players operation #u academie.var = #n academie.var
scoreboard players operation #u academie.var %= #dix academie.var
scoreboard players operation #n academie.var /= #dix academie.var
execute store result storage academie:tmp c.bonus int 1 run scoreboard players get #n academie.var
execute store result storage academie:tmp c.bonus_d int 1 run scoreboard players get #u academie.var
scoreboard players set #n academie.var 5
scoreboard players operation #n academie.var += #base affinites.var
scoreboard players operation #n academie.var += #bonus affinites.var
scoreboard players operation #n academie.var /= #dix academie.var
scoreboard players operation #u academie.var = #n academie.var
scoreboard players operation #u academie.var %= #dix academie.var
scoreboard players operation #n academie.var /= #dix academie.var
execute store result storage academie:tmp c.total int 1 run scoreboard players get #n academie.var
execute store result storage academie:tmp c.total_d int 1 run scoreboard players get #u academie.var
data modify storage academie:tmp c merge value {i:"",c:"white",avis:"Aucun point d'élément sur toi",ac:"#d8dde6"}
execute if score #montre affinites.var matches 0 run data modify storage academie:tmp c merge value {i:"",c:"#ff7a33",avis:"Dégâts normaux",ac:"white"}
execute if score #montre affinites.var matches 1 run data modify storage academie:tmp c merge value {i:"",c:"#c58bff",avis:"Dégâts normaux",ac:"white"}
execute if score #montre affinites.var matches 2 run data modify storage academie:tmp c merge value {i:"",c:"#ff8fa8",avis:"Dégâts normaux",ac:"white"}
execute if score #montre affinites.var matches 3 run data modify storage academie:tmp c merge value {i:"",c:"#2fd6dc",avis:"Dégâts normaux",ac:"white"}
# Craint ou résiste : le bonus obtenu, comparé à celui qu'un mannequin sans élément aurait donné (en %).
scoreboard players set #r academie.var 0
scoreboard players operation #r academie.var += #nether affinites.var
scoreboard players operation #r academie.var += #end affinites.var
scoreboard players operation #r academie.var += #sift affinites.var
scoreboard players operation #r academie.var += #sculk affinites.var
scoreboard players operation #r academie.var *= #base affinites.var
scoreboard players operation #r academie.var /= #200 academie.var
scoreboard players operation #k academie.var = #bonus affinites.var
scoreboard players operation #k academie.var *= #100 academie.var
scoreboard players operation #k academie.var /= #r academie.var
execute if score #montre affinites.var matches 0.. if score #k academie.var matches 104.. run data modify storage academie:tmp c merge value {avis:"Il craint ton élément !",ac:"#8ff07a"}
execute if score #montre affinites.var matches 0.. if score #k academie.var matches ..96 run data modify storage academie:tmp c merge value {avis:"Il résiste à ton élément",ac:"#ff9a8a"}
scoreboard players operation #fin academie.var = #h academie.var
scoreboard players add #fin academie.var 24
scoreboard players operation #fin2 academie.var = #h academie.var
scoreboard players add #fin2 academie.var 300
execute positioned ~ ~1.1 ~ run function academie:coup/chiffre with storage academie:tmp c
execute as @e[type=minecraft:text_display,tag=academie.compteur,distance=..4] run function academie:compteur/ecrire with storage academie:tmp c
scoreboard players set @e[type=minecraft:mannequin,tag=academie.corps,distance=..1] academie.secoue 6
playsound minecraft:entity.armor_stand.hit master @a[distance=..16] ~ ~1 ~ 1 1
execute if score #k academie.var matches 104.. if score #montre affinites.var matches 0.. run playsound minecraft:entity.experience_orb.pickup master @a[distance=..16] ~ ~1 ~ .4 1.3
particle minecraft:block{block_state:"minecraft:hay_block"} ~.3 ~1.2 ~ .15 .25 .15 0 6
