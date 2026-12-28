$data modify storage hdv:marche types[{t:$(t)}].p$(l) insert $(i) value {o:$(o),v:$(j),n:"$(n)",p:$(p)}
$data modify storage hdv:tmp g set from storage hdv:marche types[{t:$(t)}]
data modify storage hdv:tmp h set value {}
data modify storage hdv:tmp h.n set from storage hdv:tmp g.n
data modify storage hdv:tmp h.m set from storage hdv:tmp g.m
data modify storage hdv:tmp h.i set from storage hdv:tmp g.i
data modify storage hdv:tmp h.k set from storage hdv:tmp g.k
data modify storage hdv:tmp h.q set from storage hdv:tmp g.q
data modify storage hdv:tmp h.t set from storage hdv:tmp g.t
$data modify storage hdv:tmp h merge value {o:$(o),l:$(l),p:$(p),z:$(z)}
$execute unless data storage hdv:marche ventes.j$(j) run data modify storage hdv:marche ventes.j$(j) set value []
$data modify storage hdv:marche ventes.j$(j) prepend from storage hdv:tmp h
