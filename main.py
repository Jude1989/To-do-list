import task_manager as tm

tm.charger_taches()

while True:
        print("\n --------\n . Menu . \n --------\n")
        print(" . Choisissez un bouton dans le menu proposé svp :) \n")
        print(" . a. Ajouter tâche ")
        print(" . b. Afficher tâches ")
        print(" . c. Supprimer tâche ")
        print(" . d. Quitter \n")

        choix = input("Entrez votre choix : ")

        if choix == "a":
            tm.ajouter_tache()
            input_1_1 = input("\nVoulez-vous retourner au menu principal ? (y/n) : ")
            if input_1_1.lower() == "y":
                continue
            elif input_1_1.lower() == "n":
                print("Au revoir!")
                break
            else:
                print("Choix invalide. Retour au menu principal.")
                continue
        elif choix == "b":
            tm.afficher_taches()
            input_2_1 = input("\nVoulez-vous retourner au menu principal ? (y/n) : ")
            if input_2_1.lower() == "y":
                continue
            elif input_2_1.lower() == "n":
                print("Au revoir!")
                break
            else:
                print("Choix invalide. Retour au menu principal.")
                continue
        elif choix == "c":
            tm.supprimer_tache()
            input_3_1 = input("\nVoulez-vous retourner au menu principal ? (y/n) : ")
            if input_3_1.lower() == "y":
                continue
            elif input_3_1.lower() == "n":
                print("Au revoir!")
                break
            else:
                print("Choix invalide. Retour au menu principal.")
                continue
        elif choix == "d":
            print("Au revoir!")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")
     





# # Ajouter des tâches
# tm.ajouter_tache()

# # Afficher les tâches
# tm.afficher_taches()

# # Supprimer une tâche (par exemple, la première tâche)
# tm.supprimer_tache()

# # Afficher les tâches après suppression
# tm.afficher_taches()
