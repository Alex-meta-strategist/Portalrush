# Tous les joueurs proches touchent la somme entière : on ne se dispute pas le dernier coup.
execute at @s as @a[distance=..48,gamemode=!spectator] at @s run function hdv:gain/recevoir
