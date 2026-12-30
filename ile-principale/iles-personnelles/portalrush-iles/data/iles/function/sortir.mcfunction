# Il ne fait plus partie de l'île : s'il y est, il rentre en ville.
function iles:joueur/synchro
execute if dimension iles:ciel run function iles:ville
