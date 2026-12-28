# datapack d'essai : des ventes d'un vendeur imaginaire, et de quoi vendre
import json, zipfile
v=lambda s,c,l,p: f'data modify storage hdv:tmp c set value {{objet:{s}}}\nscoreboard players set #lot hdv.var {l}\nscoreboard players set #prix hdv.var {p}\nfunction essai:vendre'
L=[]
for i,ls in (("diamond",[(1,1200),(10,9500),(64,58000),(1,1150),(10,9900)]),("iron_ingot",[(1,40),(10,380),(64,2300)]),("oak_log",[(64,300)]),("grass_block",[(10,55)]),("golden_apple",[(1,2500)]),("bread",[(10,60),(64,350)]),("netherite_ingot",[(1,1250000)]),("chest",[(1,30)]),("obsidian",[(10,700)]),("ender_pearl",[(1,90),(10,850)]),("iron_pickaxe",[(1,260)]),("oak_leaves",[(64,45)]),("redstone",[(64,180)])):
    for l,p in ls: L.append(v('{id:"minecraft:%s"}'%i,0,l,p))
L.append(v('{id:"minecraft:diamond_sword",components:{"minecraft:enchantments":{"minecraft:sharpness":5,"minecraft:fire_aspect":2},"minecraft:custom_name":{text:"Fend-la-Bise",color:"gold"}}}',0,1,48000))
L.append(v('{id:"minecraft:iron_sword",components:{"minecraft:item_model":"pierrame:armes/lame_orabraise","minecraft:item_name":{text:"Lame d\'Orabraise",color:"gold"}}}',0,1,36500))
L.append(v('{id:"minecraft:carrot_on_a_stick",components:{"minecraft:item_model":"rosepine:armes/arc_meduse","minecraft:item_name":{text:"Arc de Méduse",color:"light_purple"}}}',0,1,99000))
L.append(v('{id:"minecraft:potion",components:{"minecraft:potion_contents":{potion:"minecraft:healing"}}}',0,1,75))
L.append(v('{id:"minecraft:iron_axe",components:{"minecraft:custom_name":"La hache au nom vraiment beaucoup trop long"}}',0,1,80))
F={"remplir":"\n".join(L),"vendre":"""data modify storage hdv:tmp a set value {j:9001,n:"Vendeur d essai"}
function hdv:marche/type
scoreboard players add #offres hdv.id 1
execute store result storage hdv:tmp a.t int 1 run scoreboard players get #t hdv.var
execute store result storage hdv:tmp a.l int 1 run scoreboard players get #lot hdv.var
execute store result storage hdv:tmp a.p int 1 run scoreboard players get #prix hdv.var
execute store result storage hdv:tmp a.o int 1 run scoreboard players get #offres hdv.id
scoreboard players operation #x hdv.var = #offres hdv.id
scoreboard players add #x hdv.var 500000000
execute store result storage hdv:tmp a.z int 1 run scoreboard players get #x hdv.var
function hdv:vente/ranger with storage hdv:tmp a""",
"sac":"""clear @s
give @s minecraft:diamond 45
give @s minecraft:iron_ingot 64
give @s minecraft:bread 12
give @s minecraft:diamond_sword[enchantments={sharpness:3},custom_name={text:"Lame du matin",color:"aqua"}] 1
give @s minecraft:iron_pickaxe[damage=40] 1
give @s minecraft:oak_planks 64
give @s minecraft:oak_planks 30
give @s minecraft:potion[potion_contents={potion:"minecraft:swiftness"}] 1
give @s minecraft:ender_pearl 16
give @s minecraft:shield 1
give @s minecraft:cobblestone 7
item replace entity @s container.20 with minecraft:golden_apple 3
item replace entity @s container.35 with minecraft:carrot_on_a_stick[item_model="golems:armes/marteau_graveternel",item_name={text:"Marteau du Gravéternel",color:"gold"},max_stack_size=1] 1
scoreboard players set @s skycoins 60000"""}
z=zipfile.ZipFile(__import__("sys").argv[1],"w"); z.writestr("pack.mcmeta",json.dumps({"pack":{"description":"essai","min_format":107,"max_format":9999}}))
for k,t in F.items(): z.writestr(f"data/essai/function/{k}.mcfunction",t+"\n")
z.close()
