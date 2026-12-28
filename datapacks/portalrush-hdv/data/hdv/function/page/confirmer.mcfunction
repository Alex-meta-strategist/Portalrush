data modify storage hdv:tmp d set from storage hdv:modeles confirmer
function hdv:page/petite_entete
data modify storage hdv:tmp d.body[1].item set from storage hdv:tmp y.objet
data modify storage hdv:tmp d.body[1].item.count set from storage hdv:tmp a.l
scoreboard players operation #p hdv.var = @s hdv.accord
function hdv:texte/nombre
data modify storage hdv:tmp y.p set from storage hdv:tmp z.p
data modify storage hdv:tmp y.l set from storage hdv:tmp a.l
data modify storage hdv:tmp y.v set from storage hdv:tmp o.n
function hdv:page/confirmer_texte with storage hdv:tmp y
function hdv:montrer with storage hdv:tmp
