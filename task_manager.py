import json as js

taches = []

def sauvegarder_taches():
    with open("taches.json", "w") as fichier:
        js.dump(taches, fichier, ensure_ascii = False, indent = 4)

def ajouter_tache():
    input_tache = input("\nEntrez la tâche à ajouter : \n\n")
    for tache in input_tache.split(","):
        taches.append(tache.strip())
        print(f"\nTâche '{tache.strip()}' ajoutée à la liste.")
        sauvegarder_taches()

def afficher_taches():
    if not taches:
        print("Aucune tâche dans la liste.")
    else:
        print("\n*** Liste des tâches : ***\n")
        for i, tache in enumerate(taches, start=1):
            print(f"o {i}. {tache}")

def supprimer_tache():
    afficher_taches()
    try:
        if not taches:
            print("Aucune tâche à supprimer.")
            return
        else:
            index = int(input("\nEntrez le numéro de la tâche à supprimer : \n")) - 1
            if 0 <= index < len(taches):
                taches_supprimee = taches.pop(index)
                print(f"\nTâche '{taches_supprimee}' supprimée de la liste.")
                sauvegarder_taches()
            else:        
                print("Index de tâche invalide.")
    except ValueError:
        print("Veuillez entrer un numéro valide.")

def charger_taches():
    global taches

    try:
        with open("taches.json", "r", encoding="utf-8") as fichier:
            taches = js.load(fichier)
    except FileNotFoundError:
        taches = []