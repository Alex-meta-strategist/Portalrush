# Remet le cristal et la fontaine, enlève Brumelin. Les îles des joueurs ne changent pas.   /function iles:decor/retirer
data modify storage iles:base decor set value "retire"
schedule clear iles:decor/poser
schedule clear iles:decor/poser_suite
schedule clear iles:decor/relacher
function iles:decor/retirer_attente
