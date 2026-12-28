# Quatre fois par seconde.
scoreboard players set #horloge hdv.var 0
function hdv:marchand/regarder
execute if score #discret hdv.var matches 1 run function hdv:discret/veiller
