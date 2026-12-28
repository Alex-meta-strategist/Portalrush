# Les offres d'un lot restent classées de la moins chère à la plus chère ; à prix égal, la plus ancienne passe devant.
$data modify storage hdv:tmp q set from storage hdv:marche types[{t:$(t)}].p$(l)
scoreboard players set #i hdv.var 0
function hdv:vente/rang
execute store result storage hdv:tmp a.i int 1 run scoreboard players get #i hdv.var
function hdv:vente/inscrire with storage hdv:tmp a
function hdv:marche/compter with storage hdv:tmp a
