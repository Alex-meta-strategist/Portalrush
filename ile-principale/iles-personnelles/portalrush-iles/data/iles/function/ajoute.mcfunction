function iles:joueur/synchro
$tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Tu fais partie de l'île de ","color":"#E8EEF6"},{"text":"$(pour)","color":"#FFD76A"},{"text":". ","color":"#E8EEF6"},{"text":"[Y aller]","color":"#9BE070","bold":true,"click_event":{"action":"run_command","command":"/trigger iles set 3"}}]
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.2
