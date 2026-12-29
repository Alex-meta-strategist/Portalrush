data modify storage chemins_carnaval:etat version set value "retiree"
tellraw @a {text:"Les chemins du carnaval ont été retirés.",color:"yellow"}
schedule function chemins_carnaval:ranger 200t replace
