execute if score @s ext.e matches 2 run return 0
scoreboard players set @s ext.e 2
execute positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=ext.cristal,distance=..3] if score @s ext.m = #m ext.var run tag @s remove ext.actif
execute positioned ~ ~1 ~ as @e[type=minecraft:text_display,tag=ext.texte,distance=..3] if score @s ext.m = #m ext.var run data modify entity @s text set value [{"text":"Extracteur\n","color":"#E8B060","bold":true},{"text":"Sortie pleine : vide le coffre","color":"#FF9080"}]
