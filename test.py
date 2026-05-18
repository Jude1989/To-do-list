l = ["tâche 1", "tâche 2", "tâche 3"]
for i, tache in enumerate(l, start=1):
    print(f"{i}) {tache}")

fruits = ['🍊', '🍋', '🍏', '🍒', '🥭']

for fruit in fruits:
    if fruit == '🍏':
        continue  # On ignore la pomme et on passe à l'itération suivante
    print(f"Je prépare un jus avec : {fruit}")

print("Mon cocktail de fruits est prêt !")