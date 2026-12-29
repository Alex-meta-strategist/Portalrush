data modify storage chemins_carnaval:etat version set value "56bdd2795a"
tellraw @a {text:"Les chemins du carnaval sont tracés.",color:"green"}
schedule function chemins_carnaval:ranger 200t replace
