data modify storage champ_epouvantails:etat version set value "77be19665c"
tellraw @a {text:"Le champ aux épouvantails est planté.",color:"green"}
schedule function champ_epouvantails:ranger 200t replace
