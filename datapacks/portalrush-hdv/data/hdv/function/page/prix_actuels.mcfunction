# comparer s'est arrêté sur le bon objet : k[0].
data modify storage hdv:tmp y set from storage hdv:tmp k[0]
execute if data storage hdv:tmp y.p1[0] store result score #p hdv.var run data get storage hdv:tmp y.p1[0].p
execute if data storage hdv:tmp y.p1[0] run function hdv:texte/nombre
execute if data storage hdv:tmp y.p1[0] run data modify storage hdv:tmp f.p1 set from storage hdv:tmp z.p
execute if data storage hdv:tmp y.p10[0] store result score #p hdv.var run data get storage hdv:tmp y.p10[0].p
execute if data storage hdv:tmp y.p10[0] run function hdv:texte/nombre
execute if data storage hdv:tmp y.p10[0] run data modify storage hdv:tmp f.p10 set from storage hdv:tmp z.p
execute if data storage hdv:tmp y.p64[0] store result score #p hdv.var run data get storage hdv:tmp y.p64[0].p
execute if data storage hdv:tmp y.p64[0] run function hdv:texte/nombre
execute if data storage hdv:tmp y.p64[0] run data modify storage hdv:tmp f.p64 set from storage hdv:tmp z.p
