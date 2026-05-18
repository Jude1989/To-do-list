taches = []

def ajouter_tache():
    tache = input("Entrez la tâche à ajouter : ")
    #tache = " ".join(tache for tache in tache.split(","))
    for tache in tache.split(","):
        taches.append(tache.strip())
    print(f"Tâche '{tache.strip()}' ajoutée à la liste.")

def afficher_taches():
    if not taches:
        print("Aucune tâche dans la liste.")
    else:
        print("Liste des tâches :")
        for i, tache in enumerate(taches, start=1):
            print(f"{i}. {tache}")

def supprimer_tache(index):
    if 0 <= index < len(taches):
        taches_supprimee = taches.pop(index)
        print(f"Tâche '{taches_supprimee}' supprimée de la liste.")
    else:        
        print("Index de tâche invalide.")

ajouter_tache()
afficher_taches()
supprimer_tache(0)
afficher_taches()
print(taches)