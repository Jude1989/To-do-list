from gestionnaire import GestionnaireTaches

gestionnaire = GestionnaireTaches()
gestionnaire.charger_taches()
gestionnaire.afficher_taches()
while True:    
    print("\n --------\n . Menu . \n --------\n")
    print(" Bienvenue dans votre gestionnaire de tâches: ")
    print("\n Choisissez un bouton dans le menu proposé svp :) \n")
    print(" . a. Ajouter tâche ")
    print(" . b. Afficher tâches ")
    print(" . c. Supprimer tâche ")
    print(" . d. Marquer comme terminée ")
    print(" . e. Quitter \n")
    
    choix = input("Entrez votre choix : ")    
    if choix == "a":  
        titre = input("Entrez la tâche : ")   
        gestionnaire.ajouter_tache(titre)
        gestionnaire.etape_suivante()
    elif choix == "b":
        print("\n")
        gestionnaire.afficher_taches()
        gestionnaire.etape_suivante()
    elif choix == "c":
        print("\n")
        gestionnaire.afficher_taches()
        index = int(input("Entrez le numéro de la tâche à supprimer : ")) - 1
        gestionnaire.supprimer_tache(index)
        gestionnaire.etape_suivante()
    elif choix == "d":
        print("\n")
        gestionnaire.afficher_taches()
        index = int(input("Entrez le numéro de la tâche à marquer comme terminée : ")) - 1
        gestionnaire.marquer_tache_terminee(index)
        gestionnaire.etape_suivante()
    elif choix == "e":
        print("\n")
        print("Au revoir!\n")
        break
    else:
        print("\n")
        print("Choix invalide. Veuillez réessayer.")

# Plusieurs facons de creer une instance de la classe :
# 1) appeler la classe Tache :tache1 = Tache("Faire les courses")
# 2) creer une 2eme classe GestionnaireTaches, et ajouter une instance de la classe Tache dans une instance de la classe GestionnaireTache, puis affecter cette instance à une variable, en appeler une fonction Python sur l'instance de classe GestionnaireTaches : tache_supprimee = self.taches.pop(index)
# 3) creer une 2eme classe GestionnaireTaches, et ajouter une instance de la classe Tache dans une instance de la classe GestionnaireTache, puis, puis designer l'instance de la classe Tache en l'indexer : self.taches[index].marquer_terminee()