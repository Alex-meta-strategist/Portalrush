# Le journal des 100 dernières ventes, pour départager une dispute : /data get storage hdv:journal ventes
data modify storage hdv:tmp b set value {}
function hdv:joueur/nommer
data modify storage hdv:tmp b.acheteur set from storage hdv:tmp a.n
data modify storage hdv:tmp b.vendeur set from storage hdv:tmp o.n
data modify storage hdv:tmp b.objet set from storage hdv:tmp y.n
data modify storage hdv:tmp b.lot set from storage hdv:tmp a.l
data modify storage hdv:tmp b.prix set from storage hdv:tmp o.p
execute unless data storage hdv:journal ventes run data modify storage hdv:journal ventes set value []
data modify storage hdv:journal ventes prepend from storage hdv:tmp b
data remove storage hdv:journal ventes[100]
