data modify storage chemins:etat version set value "60418194e5"
tellraw @a {text:"Les chemins de campagne sont tracés.",color:"green"}
execute in minecraft:overworld run forceload add -80 80 -16 128
execute in minecraft:overworld run forceload add 64 32 112 80
schedule function chemins:installer/calme 150s replace
