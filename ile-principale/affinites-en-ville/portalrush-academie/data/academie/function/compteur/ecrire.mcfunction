scoreboard players operation @s academie.fin = #fin2 academie.var
$data modify entity @s text set value ["",{text:"$(total),$(total_d)\n",color:"$(c)",bold:true},{text:"Arme $(arme),$(arme_d)  ",color:"white"},{text:"$(i)",font:"affinites:icones",color:"white"},{text:" +$(bonus),$(bonus_d)\n",color:"$(c)"},{text:"$(avis)",color:"$(ac)"}]
data merge entity @s {transformation:{scale:[.95f,.95f,.95f]}}
