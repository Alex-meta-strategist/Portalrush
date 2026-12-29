function iles:joueur/synchro
function iles:donjon
execute if score #donjon iles.var matches 1 run return run tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Ton île est prête. Elle t'attend à la sortie du donjon.","color":"#E8EEF6"}]
function iles:aller
tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Voilà ton île ! Le générateur, au bout de l'allée, est un coffre qui se remplit tout seul. L'Île de poche, à ton 9e emplacement, t'y ramène quand tu veux.","color":"#E8EEF6"}]
