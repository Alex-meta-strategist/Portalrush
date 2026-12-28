data modify storage hdv:tmp d set from storage hdv:modeles vente
function hdv:page/entete
function hdv:page/nb_ventes
function hdv:page/vente_nb
data modify storage hdv:tmp l set value []
data modify storage hdv:tmp l set from entity @s Inventory
function hdv:page/vente_case
function hdv:montrer with storage hdv:tmp
