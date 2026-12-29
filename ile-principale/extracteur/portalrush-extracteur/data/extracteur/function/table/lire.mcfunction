# L'objet en main : #tenu, #niveau, #cout, et ses points.
scoreboard players set #tenu ext.var 0
scoreboard players set #niveau ext.var 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{affinites:{}}] run return 0
scoreboard players set #tenu ext.var 1
# Une armure trouvée avant les bonus tire le sien maintenant : le cristal ne doit pas le lui faire perdre.
execute if items entity @s weapon.mainhand *[minecraft:equippable,!minecraft:custom_data~{affinites_tire:1b}] run function affinites:bonus/armure {ou:"weapon.mainhand"}
data modify storage extracteur:tmp i set from entity @s SelectedItem
data modify storage extracteur:tmp o set from storage extracteur:tmp i.components."minecraft:custom_data"
function extracteur:compter
execute if data storage extracteur:tmp o.cristaux store result score #niveau ext.var run data get storage extracteur:tmp o.cristaux
scoreboard players operation #cout ext.var = #niveau ext.var
scoreboard players add #cout ext.var 1
scoreboard players operation #cout ext.var *= #parniveau ext.var
