$data modify storage iles:base iles.i$(t).dem append value {j:$(j),nom:"$(nom)"}
$data modify storage iles:tmp msg set value ["",{"text":"Demande envoyée à $(pour).","color":"#9BE070"}]
$execute as @a[scores={iles.id=$(o)}] at @s run function iles:demande_recue {j:$(j),nom:"$(nom)"}
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.2
function iles:page/rejoindre
