data modify storage arbres_plateau:etat version set value "retiree"
tellraw @a {text:"Les arbres du plateau ont été retirés.",color:"yellow"}
schedule function arbres_plateau:ranger 200t replace
