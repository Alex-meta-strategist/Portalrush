# Cherche l'objet c.objet dans le marché, exactement le même (enchantements, usure, nom). Le crée s'il est nouveau. Sortie : #t.
scoreboard players set #t hdv.var 0
data modify storage hdv:tmp k set value []
function hdv:marche/meme_id with storage hdv:tmp c.objet
function hdv:marche/comparer
execute if score #t hdv.var matches 0 run function hdv:marche/nouveau_type
