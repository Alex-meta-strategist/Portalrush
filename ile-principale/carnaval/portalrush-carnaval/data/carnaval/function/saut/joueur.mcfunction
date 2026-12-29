execute if entity @s[gamemode=creative,tag=!carnaval.saut] run return 0
execute if entity @s[tag=!carnaval.saut,x=-229,y=251,z=92,dx=4,dy=6,dz=4] run return run function carnaval:saut/entrer
execute if entity @s[tag=!carnaval.saut] run return run function carnaval:saut/intrus
execute if entity @s[x=-229,y=251.5,z=98,dx=2,dy=1,dz=2] run function carnaval:saut/etape/0
execute if entity @s[x=-227,y=253.5,z=104,dx=2,dy=1,dz=2] run function carnaval:saut/etape/1
execute if entity @s[x=-225,y=250.5,z=111,dx=2,dy=1,dz=2] run function carnaval:saut/etape/2
execute if entity @s[x=-224,y=246.5,z=119,dx=2,dy=1,dz=2] run function carnaval:saut/etape/3
execute if entity @s[x=-230,y=248.5,z=120,dx=2,dy=1,dz=2] run function carnaval:saut/etape/4
execute if entity @s[x=-237,y=244.5,z=115,dx=2,dy=1,dz=2] run function carnaval:saut/etape/5
execute if entity @s[x=-245,y=244.5,z=107,dx=2,dy=1,dz=2] run function carnaval:saut/etape/6
execute if entity @s[x=-251,y=241.5,z=101,dx=2,dy=1,dz=2] run function carnaval:saut/etape/7
execute if entity @s[x=-258,y=243.5,z=95,dx=4,dy=1,dz=4] run function carnaval:saut/etape/8
execute if entity @s[x=-265,y=240.5,z=90,dx=2,dy=1,dz=2] run function carnaval:saut/etape/9
execute if entity @s[x=-272,y=236.5,z=94,dx=2,dy=1,dz=2] run function carnaval:saut/etape/10
execute if entity @s[x=-271,y=238.5,z=100,dx=2,dy=1,dz=2] run function carnaval:saut/etape/11
execute if entity @s[x=-269,y=235.5,z=108,dx=2,dy=1,dz=2] run function carnaval:saut/etape/12
execute if entity @s[x=-266,y=232.5,z=116,dx=2,dy=1,dz=2] run function carnaval:saut/etape/13
execute if entity @s[x=-263,y=232.5,z=126,dx=2,dy=1,dz=2] run function carnaval:saut/etape/14
execute if entity @s[x=-262,y=234.5,z=132,dx=2,dy=1,dz=2] run function carnaval:saut/etape/15
execute if entity @s[x=-262,y=230.5,z=140,dx=4,dy=1,dz=4] run function carnaval:saut/etape/16
execute if entity @s[x=-270,y=226.5,z=140,dx=2,dy=1,dz=2] run function carnaval:saut/etape/17
execute if entity @s[x=-275,y=228.5,z=135,dx=2,dy=1,dz=2] run function carnaval:saut/etape/18
execute if entity @s[x=-282,y=224.5,z=129,dx=2,dy=1,dz=2] run function carnaval:saut/etape/19
execute if entity @s[x=-289,y=220.5,z=123,dx=2,dy=1,dz=2] run function carnaval:saut/etape/20
execute if entity @s[x=-297,y=220.5,z=115,dx=2,dy=1,dz=2] run function carnaval:saut/etape/21
execute if entity @s[x=-303,y=222.5,z=111,dx=2,dy=1,dz=2] run function carnaval:saut/etape/22
execute if entity @s[x=-308,y=218.5,z=118,dx=2,dy=1,dz=2] run function carnaval:saut/etape/23
execute if entity @s[x=-307,y=214.5,z=126,dx=4,dy=1,dz=4] run function carnaval:saut/etape/24
execute if entity @s[x=-303,y=211.5,z=136,dx=2,dy=1,dz=2] run function carnaval:saut/etape/25
execute if entity @s[x=-302,y=213.5,z=142,dx=2,dy=1,dz=2] run function carnaval:saut/etape/26
execute if entity @s[x=-229,y=251,z=92,dx=4,dy=6,dz=4] run scoreboard players set @s carnaval.bas 246
execute if entity @s[x=-318,y=212,z=144,dx=8,dy=5,dz=8] run return run function carnaval:saut/arrivee
execute store result score @s carnaval.y run data get entity @s Pos[1]
execute if score @s carnaval.y < @s carnaval.bas run function carnaval:saut/chute
