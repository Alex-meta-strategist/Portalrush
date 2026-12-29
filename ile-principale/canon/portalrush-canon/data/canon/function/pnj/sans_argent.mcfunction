tag @s remove canon.pret
tellraw @s ["", {"text": "Boutefeu : ", "color": "#FFB45A", "bold": true}, {"text": "La poudre coûte cher : c'est "}, {"text": "500 Skycoins", "color": "gold"}, {"text": ". Tu n'en as que "}, {"score": {"name": "@s", "objective": "skycoins"}, "color": "gold"}, {"text": "."}]
playsound minecraft:entity.villager.no master @s ~ ~ ~ 1 0.8
