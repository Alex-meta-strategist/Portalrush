$clear @s minecraft:amethyst_shard[minecraft:custom_data~{cristal:"nether"}] $(c)
$item modify entity @s weapon.mainhand {type:"minecraft:set_custom_data",tag:{cristaux:$(n),affinites_bonus:{nether:$(v)}}}
$item modify entity @s weapon.mainhand {type:"minecraft:set_lore",mode:"append",lore:[["",{"text":"","font":"affinites:icones","color":"white","italic":false},{"text":" +1 Nether","color":"#ff7a33","italic":false},{"text":"  cristal $(n)/3","color":"#8f8f9a","italic":false}]]}
