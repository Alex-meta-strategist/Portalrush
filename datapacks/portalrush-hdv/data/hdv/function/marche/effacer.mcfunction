# Retire l'offre a {t,l,o,v} partout où elle est notée.
$data remove storage hdv:marche types[{t:$(t)}].p$(l)[{o:$(o)}]
$data remove storage hdv:marche ventes.j$(v)[{o:$(o)}]
function hdv:marche/compter with storage hdv:tmp a
