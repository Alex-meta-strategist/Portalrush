data modify storage carriere:etat version set value "retiree"
tellraw @a {text:"La carrière a été retirée.",color:"yellow"}
schedule function carriere:ranger 200t replace
