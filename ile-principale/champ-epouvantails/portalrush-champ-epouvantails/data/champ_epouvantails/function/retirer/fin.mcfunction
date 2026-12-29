data modify storage champ_epouvantails:etat version set value "retiree"
tellraw @a {text:"Le champ aux épouvantails a été retiré.",color:"yellow"}
schedule function champ_epouvantails:ranger 200t replace
