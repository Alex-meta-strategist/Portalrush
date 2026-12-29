tag @s remove canon.pret
scoreboard players operation @s skycoins -= #prix canon.var
tellraw @s ["", {"text": "Boutefeu : ", "color": "#FFB45A", "bold": true}, {"text": "En place ! "}, {"text": "-500 Skycoins", "color": "gold"}, {"text": " (il t'en reste "}, {"score": {"name": "@s", "objective": "skycoins"}}, {"text": ")."}]
scoreboard players set @s canon.t 0
scoreboard players set @s canon.mort 0
ride @s dismount
tag @s add canon.vol
function canon:vol/asseoir
