execute if data storage iles:tmp msg run data modify storage iles:tmp d.body append value {type:"minecraft:plain_message",contents:"",width:310}
execute if data storage iles:tmp msg run data modify storage iles:tmp d.body[-1].contents set from storage iles:tmp msg
data remove storage iles:tmp msg
function iles:page/ouvrir with storage iles:tmp
