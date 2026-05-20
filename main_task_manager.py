import task_manager as tm

tm.charger_taches()

while True:
        print("\n --------\n . Menu . \n --------\n")
        print(f" Voici les tâches dans votre gestionnaire de tâches: ")
        print("\n")
        tm.afficher_taches()
        print("\n Choisissez un bouton dans le menu proposé svp :) \n")
        print(" . a. Ajouter tâche ")
        print(" . b. Afficher tâches ")
        print(" . c. Supprimer tâche ")
        print(" . d. Quitter \n")

        choix = input("Entrez votre choix : ")

        if choix == "a":
            tm.ajouter_tache()
            tm.etape_suivante()
        elif choix == "b":
            print("\n")
            tm.afficher_taches()
            tm.etape_suivante()
        elif choix == "c":
            print("\n")
            tm.supprimer_tache()
            tm.etape_suivante()
        elif choix == "d":
            print("\n")
            print("Au revoir!\n")
            break
        else:
            print("\n")
            print("Choix invalide. Veuillez réessayer.")
     





# # Ajouter des tâches
# tm.ajouter_tache()

# # Afficher les tâches
# tm.afficher_taches()

# # Supprimer une tâche (par exemple, la première tâche)
# tm.supprimer_tache()

# # Afficher les tâches après suppression
# tm.afficher_taches()
