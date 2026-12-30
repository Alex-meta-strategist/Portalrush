data modify storage arbres_plateau:etat version set value "e901c42e96"
tellraw @a {text:"Les arbres du plateau sont plantés.",color:"green"}
schedule function arbres_plateau:ranger 200t replace
