execute in minecraft:overworld run fill -396 236 -89 -369 244 -58 air replace water
execute in minecraft:overworld run fill -368 236 -89 -341 244 -58 air replace water
execute in minecraft:overworld run setblock -381 238 -79 air
execute in minecraft:overworld run setblock -381 238 -79 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -381 239 -80 air
execute in minecraft:overworld run setblock -381 239 -80 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -381 240 -81 air
execute in minecraft:overworld run setblock -381 240 -81 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -381 241 -82 air
execute in minecraft:overworld run setblock -381 241 -82 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -381 242 -85 air
execute in minecraft:overworld run setblock -381 242 -85 polished_diorite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -381 243 -86 air
execute in minecraft:overworld run setblock -381 243 -86 polished_diorite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -381 244 -87 air
execute in minecraft:overworld run setblock -381 244 -87 polished_diorite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 238 -79 air
execute in minecraft:overworld run setblock -380 238 -79 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 239 -80 air
execute in minecraft:overworld run setblock -380 239 -80 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 240 -81 air
execute in minecraft:overworld run setblock -380 240 -81 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 241 -82 air
execute in minecraft:overworld run setblock -380 241 -82 polished_andesite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 242 -85 air
execute in minecraft:overworld run setblock -380 242 -85 polished_diorite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 243 -86 air
execute in minecraft:overworld run setblock -380 243 -86 polished_diorite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
execute in minecraft:overworld run setblock -380 244 -87 air
execute in minecraft:overworld run setblock -380 244 -87 polished_diorite_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]
data modify storage carriere_agrandie:etat version set value "retiree"
tellraw @a {text:"L'agrandissement de la carrière a été retiré.",color:"yellow"}
schedule function carriere_agrandie:ranger 200t replace
