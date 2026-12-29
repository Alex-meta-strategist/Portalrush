# Arguments : n (dégâts), i (icône), c (couleur), s (taille), fin (« ! » si le monstre craint l'élément)
scoreboard players operation #fin affinites.var = #t affinites.var
scoreboard players add #fin affinites.var 18
scoreboard players operation #chiffres affinites.var = #fin affinites.var
scoreboard players add #chiffres affinites.var 5
$summon minecraft:text_display ~ ~ ~ {Tags:["affinites.chiffre","affinites.neuf"],billboard:"center",background:0,shadow:1b,view_range:0.5f,brightness:{sky:15,block:15},text:["",{text:"$(i)",font:"affinites:icones",color:"white"},{text:" $(n)$(fin)",color:"$(c)",bold:true}],transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[$(s),$(s),$(s)],right_rotation:[0f,0f,0f,1f]}}
execute as @e[type=minecraft:text_display,tag=affinites.neuf,distance=..1] at @s run function affinites:coup/chiffre_naitre
