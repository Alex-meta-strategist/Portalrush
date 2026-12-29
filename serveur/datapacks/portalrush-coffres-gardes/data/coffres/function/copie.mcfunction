data modify storage coffres:t c set from storage coffres:t l[0]
data remove storage coffres:t l[0]
function coffres:une with storage coffres:t c
execute if data storage coffres:t l[0] run function coffres:copie
