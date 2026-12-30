execute if score #n affinites.var matches ..9 run return run scoreboard players operation #pa affinites.var = #n affinites.var
scoreboard players operation #u affinites.var = #n affinites.var
scoreboard players operation #u affinites.var %= #10 affinites.var
scoreboard players operation #n affinites.var /= #10 affinites.var
scoreboard players operation #pa affinites.var = #n affinites.var
scoreboard players operation #pb affinites.var = #u affinites.var
execute if score #n affinites.var matches ..9 run return 0
scoreboard players operation #pc affinites.var = #u affinites.var
scoreboard players operation #pb affinites.var = #n affinites.var
scoreboard players operation #pb affinites.var %= #10 affinites.var
scoreboard players operation #pa affinites.var /= #10 affinites.var
