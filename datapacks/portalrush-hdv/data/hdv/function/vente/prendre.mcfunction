scoreboard players set #pris hdv.var 0
$execute store success score #pris hdv.var run item modify entity @s container.$(s) {type:"minecraft:set_count",count:-$(l),add:true}
