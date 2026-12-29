# Recopie les scores sur la fiche : une ligne de texte par élément (l), et les chiffres du panneau (d, dix par élément, -1 = rien).
data modify storage affinites:fiche l set value []
data modify storage affinites:fiche d set value [-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f,-1f]
execute if score @s affinites.nether matches ..0 run data modify storage affinites:fiche l append value ["",{text:"",font:"affinites:icones",color:"white",italic:false},{text:" Nether 0",color:"#75757f",italic:false}]
execute if score @s affinites.nether matches 1.. run function affinites:fiche/element/nether
execute if score @s affinites.end matches ..0 run data modify storage affinites:fiche l append value ["",{text:"",font:"affinites:icones",color:"white",italic:false},{text:" End 0",color:"#75757f",italic:false}]
execute if score @s affinites.end matches 1.. run function affinites:fiche/element/end
execute if score @s affinites.sift matches ..0 run data modify storage affinites:fiche l append value ["",{text:"",font:"affinites:icones",color:"white",italic:false},{text:" Sift 0",color:"#75757f",italic:false}]
execute if score @s affinites.sift matches 1.. run function affinites:fiche/element/sift
execute if score @s affinites.sculk matches ..0 run data modify storage affinites:fiche l append value ["",{text:"",font:"affinites:icones",color:"white",italic:false},{text:" Sculk 0",color:"#75757f",italic:false}]
execute if score @s affinites.sculk matches 1.. run function affinites:fiche/element/sculk
function affinites:fiche/poser with storage affinites:fiche
