# Un monstre touche @s : tous les coups des monstres passent par ici.
# Arguments : degats, magie (part élémentaire du coup, en %), element (son affinité, ou ""), par (qui frappe, ou "")
$data modify storage moteur:coup c set value {degats:$(degats)f,magie:$(magie),genre:"minecraft:mob_attack",element:"$(element)",par:"$(par)"}
execute if entity @s[type=minecraft:player] run function moteur:frapper/resister
execute if data storage moteur:coup c{par:""} run return run function moteur:frapper/anonyme with storage moteur:coup c
function moteur:frapper/blesser with storage moteur:coup c
