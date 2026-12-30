# Un joueur a touché quelqu'un (progrès affinites:coup_porte) : son affinité ajoute des dégâts.
advancement revoke @s only affinites:coup_porte
# l'arme vient peut-être de changer
function affinites:porter/compter
scoreboard players set #total affinites.var 0
scoreboard players operation #total affinites.var += #nether affinites.var
scoreboard players operation #total affinites.var += #end affinites.var
scoreboard players operation #total affinites.var += #sift affinites.var
scoreboard players operation #total affinites.var += #sculk affinites.var
tag @s add affinites.frappeur
execute at @s as @e[tag=moteur.monstre,distance=..64,nbt={HurtTime:10s}] run function affinites:coup/monstre
# les créatures ordinaires attendent le tick suivant : le jeu compte leurs dégâts juste après
execute if score #total affinites.var matches 1.. at @s as @e[type=#affinites:creatures,tag=!moteur.monstre,distance=..8,nbt={HurtTime:10s}] run tag @s add affinites.touchee
tag @s remove affinites.frappeur
