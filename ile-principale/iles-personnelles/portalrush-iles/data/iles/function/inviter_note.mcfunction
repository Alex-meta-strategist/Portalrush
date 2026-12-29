$data modify storage iles:base joueurs.j$(t).inv append value {n:$(n),nom:"$(nom)"}
$data modify storage iles:tmp msg set value ["",{"text":"Invitation envoyée à $(pour).","color":"#9BE070"}]
$execute as @a[scores={iles.id=$(t)}] at @s run function iles:invitation_recue {n:$(n),nom:"$(nom)"}
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.2
function iles:page/inviter
