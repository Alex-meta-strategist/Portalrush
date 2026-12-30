execute unless data storage iles:base chantiers[0] run return 0
function iles:creer/chantier_un with storage iles:base chantiers[0]
execute if data storage iles:base chantiers[0] run schedule function iles:creer/chantier 10t replace
