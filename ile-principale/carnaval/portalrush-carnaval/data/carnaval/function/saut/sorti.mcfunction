# Tombé plus bas que la zone, ou parti ailleurs.
execute if entity @s[x=-335,y=60,z=60,dx=150,dy=250,dz=130] if score @s carnaval.y < @s carnaval.bas run return run function carnaval:saut/chute
function carnaval:saut/finir
