execute in minecraft:overworld run setworldspawn 16 302 127 0 0
gamerule minecraft:respawn_radius 10
data modify storage ville:etat version set value "retiree"
tellraw @a {text:"La ville a été retirée, le terrain est comme avant.",color:"yellow"}
