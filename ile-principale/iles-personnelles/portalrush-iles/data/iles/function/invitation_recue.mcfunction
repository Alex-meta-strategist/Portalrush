$tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"$(nom)","color":"#FFD76A"},{"text":" t'invite sur son île. ","color":"#E8EEF6"},{"text":"[Rejoindre]","color":"#9BE070","bold":true,"click_event":{"action":"run_command","command":"/trigger iles set $(n)25"}}]
playsound minecraft:block.note_block.chime player @s ~ ~ ~ 1 1.2
