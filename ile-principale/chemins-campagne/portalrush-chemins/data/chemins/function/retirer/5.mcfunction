execute in minecraft:overworld run forceload add -96 -63 -65 -40
execute in minecraft:overworld unless loaded -96 300 -63 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -96 300 -47 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -96 300 -40 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -80 300 -63 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -80 300 -47 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -80 300 -40 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -65 300 -63 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -65 300 -47 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld unless loaded -65 300 -40 run return run schedule function chemins:retirer/5 10t replace
execute in minecraft:overworld run place template chemins:origine/m3_m2 -96 297 -63
execute in minecraft:overworld run place template chemins:origine/m3_m2 -96 297 -63
execute in minecraft:overworld run forceload remove -96 -63 -65 -40
schedule function chemins:retirer/6 3t replace
