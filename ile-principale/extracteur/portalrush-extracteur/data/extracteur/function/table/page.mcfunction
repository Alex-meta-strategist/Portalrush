scoreboard players enable @s ext
function extracteur:table/lire
execute if score #tenu ext.var matches 0 run data modify storage extracteur:tmp d set value {"type":"minecraft:multi_action","title":{"text":"Table de sertissage","color":"#FFD76A","bold":true},"external_title":"Table de sertissage","body":[{"type":"minecraft:plain_message","contents":["",{"text":"Tiens dans ta main l'arme ou l'armure à renforcer, puis clique sur la table.\n\n","color":"#D8DDE6"},{"text":"Un cristal s'ajoute à un équipement qui a déjà son affinité. Il lui faut des cristaux du même élément, tirés d'un extracteur.","color":"#B8C0CC"}],"width":280}],"actions":[],"columns":1,"can_close_with_escape":true,"pause":false,"after_action":"none"}
execute if score #tenu ext.var matches 1 run function extracteur:table/page_objet
data modify storage extracteur:tmp d.actions append value {"label":{"text":"Fermer","color":"#D8DDE6"},"width":230,"tooltip":"","action":{"type":"minecraft:run_command","command":"trigger ext set 9"}}
execute if data storage extracteur:tmp msg run data modify storage extracteur:tmp d.body append value {"type":"minecraft:plain_message","contents":"","width":280}
execute if data storage extracteur:tmp msg run data modify storage extracteur:tmp d.body[-1].contents set from storage extracteur:tmp msg
data remove storage extracteur:tmp msg
function extracteur:table/ouvrir with storage extracteur:tmp
