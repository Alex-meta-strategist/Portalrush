execute in minecraft:overworld run forceload add 128 128 159 159
execute in minecraft:overworld unless loaded 128 300 128 run return run schedule function lumieres:poser/118 10t replace
execute in minecraft:overworld unless loaded 128 300 159 run return run schedule function lumieres:poser/118 10t replace
execute in minecraft:overworld unless loaded 159 300 128 run return run schedule function lumieres:poser/118 10t replace
execute in minecraft:overworld unless loaded 159 300 159 run return run schedule function lumieres:poser/118 10t replace
execute in minecraft:overworld if block 129 97 130 #minecraft:air run setblock 129 97 130 minecraft:light[level=12]
execute in minecraft:overworld if block 131 96 129 #minecraft:air run setblock 131 96 129 minecraft:light[level=12]
execute in minecraft:overworld if block 132 97 131 #minecraft:air run setblock 132 97 131 minecraft:light[level=12]
execute in minecraft:overworld if block 134 96 128 #minecraft:air run setblock 134 96 128 minecraft:light[level=12]
execute in minecraft:overworld if block 134 97 130 #minecraft:air run setblock 134 97 130 minecraft:light[level=12]
execute in minecraft:overworld if block 134 98 132 #minecraft:air run setblock 134 98 132 minecraft:light[level=12]
execute in minecraft:overworld if block 134 101 137 #minecraft:air run setblock 134 101 137 minecraft:light[level=12]
execute in minecraft:overworld if block 136 97 129 #minecraft:air run setblock 136 97 129 minecraft:light[level=12]
execute in minecraft:overworld if block 137 98 131 #minecraft:air run setblock 137 98 131 minecraft:light[level=12]
execute in minecraft:overworld if block 138 86 131 #minecraft:air run setblock 138 86 131 minecraft:light[level=12]
execute in minecraft:overworld if block 140 99 130 #minecraft:air run setblock 140 99 130 minecraft:light[level=12]
execute in minecraft:overworld if block 141 98 128 #minecraft:air run setblock 141 98 128 minecraft:light[level=12]
execute in minecraft:overworld if block 142 99 129 #minecraft:air run setblock 142 99 129 minecraft:light[level=12]
execute in minecraft:overworld if block 143 89 129 #minecraft:air run setblock 143 89 129 minecraft:light[level=12]
execute in minecraft:overworld if block 152 85 128 #minecraft:air run setblock 152 85 128 minecraft:light[level=12]
execute in minecraft:overworld if block 152 92 128 #minecraft:air run setblock 152 92 128 minecraft:light[level=12]
execute in minecraft:overworld if block 153 72 132 #minecraft:air run setblock 153 72 132 minecraft:light[level=12]
execute in minecraft:overworld if block 154 85 129 #minecraft:air run setblock 154 85 129 minecraft:light[level=12]
execute in minecraft:overworld if block 155 85 131 #minecraft:air run setblock 155 85 131 minecraft:light[level=12]
execute in minecraft:overworld if block 156 72 128 #minecraft:air run setblock 156 72 128 minecraft:light[level=12]
execute in minecraft:overworld if block 159 73 134 #minecraft:air run setblock 159 73 134 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 128 128 159 159
schedule function lumieres:poser/119 2t replace
