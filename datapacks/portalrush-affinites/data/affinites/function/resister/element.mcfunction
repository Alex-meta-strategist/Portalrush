# Argument : element
$scoreboard players operation #resistance affinites.var = @s affinites.$(element)
execute unless score #resistance affinites.var matches 1.. run return 0
function affinites:formule
scoreboard players operation #element affinites.var *= #facteur affinites.var
scoreboard players operation #element affinites.var /= #1000 affinites.var
$function affinites:resister/effet/$(element)
