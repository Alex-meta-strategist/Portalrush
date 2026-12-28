scoreboard players set #fait hdv.var 1
function hdv:bourse/ajouter
scoreboard players operation @s hdv.gagne += #g hdv.var
$tellraw @s ["",{text:"Hôtel des ventes : ",color:"light_purple"},{selector:"@a[tag=hdv.acheteur,limit=1]"},{text:" t'a acheté $(n) ×"},{nbt:"a.l",storage:"hdv:tmp"},{text:". "},{text:"+",color:"gold"},{score:{name:"#g",objective:"hdv.var"},color:"gold"},{text:" Skycoins",color:"gold"}]
execute at @s run playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .5 1.4
