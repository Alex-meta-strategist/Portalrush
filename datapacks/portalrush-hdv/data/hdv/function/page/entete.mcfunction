scoreboard players operation #p hdv.var = @s skycoins
function hdv:texte/nombre
data modify storage hdv:tmp d.body[0].contents.extra[17].text set from storage hdv:tmp z.gp
execute if score #m hdv.var matches 1 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Achat effectué ! L'objet est dans ton inventaire.","color":"#C0F088"}
execute if score #m hdv.var matches 2 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Objet mis en vente !","color":"#C0F088"}
execute if score #m hdv.var matches 3 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Vente annulée, l'objet t'est rendu.","color":"#C0F088"}
execute if score #m hdv.var matches 10 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Tu n'as pas assez de Skycoins.","color":"#FFA8A0"}
execute if score #m hdv.var matches 11 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Ton inventaire est plein : libère une case.","color":"#FFA8A0"}
execute if score #m hdv.var matches 12 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Trop tard, quelqu'un vient de l'acheter.","color":"#FFA8A0"}
execute if score #m hdv.var matches 13 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"C'est ta propre vente : annule-la dans Mes ventes.","color":"#FFA8A0"}
execute if score #m hdv.var matches 14 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Tu as déjà le maximum de ventes en cours.","color":"#FFA8A0"}
execute if score #m hdv.var matches 15 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Cet objet n'est plus à la même place.","color":"#FFA8A0"}
execute if score #m hdv.var matches 16 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Tu n'en as pas assez pour ce lot.","color":"#FFA8A0"}
execute if score #m hdv.var matches 17 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Prix trop haut : 9 999 999 au maximum.","color":"#FFA8A0"}
execute if score #m hdv.var matches 18 run data modify storage hdv:tmp d.body[0].contents.extra[1] set value {"text":"Cette vente vient de se conclure !","color":"#FFE8A0"}
