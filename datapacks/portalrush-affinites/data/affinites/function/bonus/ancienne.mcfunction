# Une arme trouvée avant les affinités.   Arguments : arme (son modificateur), niveau (celui de son île)
$item modify entity @s weapon.mainhand $(arme)
$function affinites:bonus/niveau_$(niveau)
