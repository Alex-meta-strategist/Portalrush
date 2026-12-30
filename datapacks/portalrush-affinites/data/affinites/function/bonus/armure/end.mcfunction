# Arguments : ou (la place de la pièce), n (les points)
$item modify entity @s $(ou) {type:"minecraft:set_custom_data",tag:{affinites_bonus:{end:$(n)}}}
$item modify entity @s $(ou) {type:"minecraft:set_lore",mode:"append",lore:[["",{text:"",font:"affinites:icones",color:"white",italic:false},{text:" +$(n) End",color:"#c58bff",italic:false},{text:"  bonus",color:"#8f8f9a",italic:false}]]}
