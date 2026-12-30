# Enlève Facette et la table, et remet le terrain. Les machines des îles restent.   /function extracteur:decor/retirer
data modify storage extracteur:etat version set value "retire"
schedule clear extracteur:decor/poser
schedule clear extracteur:decor/poser_suite
function extracteur:decor/retirer_attente
