scoreboard players set @s iles.clic 0
execute unless items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{iles_poche:1b}] run return 0
function iles:donjon
execute if score #donjon iles.var matches 1 run return run title @s actionbar {"text":"Pas pendant un donjon","color":"#FF9080"}
function iles:couper
playsound minecraft:item.book.page_turn master @s ~ ~ ~ .7 1.1
function iles:page/accueil
