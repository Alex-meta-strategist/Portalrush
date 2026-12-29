# Arguments : ou (la place de la pièce), n (les points)
$item modify entity @s $(ou) {type:"minecraft:set_custom_data",tag:{affinites_bonus:{sift:$(n)}}}
$item modify entity @s $(ou) {type:"minecraft:set_lore",mode:"append",lore:[["",{text:"",font:"affinites:icones",color:"white",italic:false},{text:" +$(n) Sift",color:"#ff8fa8",italic:false},{text:"  bonus",color:"#8f8f9a",italic:false}]]}
