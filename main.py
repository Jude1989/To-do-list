from gestionnaire import GestionnaireTaches

gestionnaire = GestionnaireTaches() 
gestionnaire.charger_taches() 

# ============= Fonctions utilitaires ================

def pause():
    input("\nAppuyez sur Entrée pour continuer...")


def demande_index():

    gestionnaire.afficher_taches()
    
    try:
        return int(input("\nEntrez le numéro de la tâche : ")) - 1
    except ValueError:
        print("\nEntrée invalide.")
        return None

def afficher_resultat(tache, message_ok):
    if tache:
        print(f"{message_ok}{tache.titre}")
    else:
        print("\nIndex de tâche invalide.")

def valider_index(index):
    return index is not None and 0 <= index < len(gestionnaire.taches)


# ============= Actions ================

def ajouter():
    titre = input("Entrez la tâche : ") 
    tache = gestionnaire.ajouter_tache(titre) 

    if tache:
        print(f"\nTâche ajoutée : {titre}")

    pause()


def supprimer():
    index = demande_index()
    if not valider_index(index):
        print("\nIndex de tâche invalide.")
        pause()
        return
    
    tache = gestionnaire.supprimer_tache(index)

    afficher_resultat(
        tache, 
        "Tâche supprimée : "
        )

    pause()

def terminee():
    index = demande_index()
    if not valider_index(index):
        print("\nIndex de tâche invalide.")
        pause()
        return
    
    tache = gestionnaire.marquer_tache_terminee(index)

    afficher_resultat(
        tache,
        "Tâche marquée comme terminée : "
    )

    pause()


def priorite():
    index = demande_index()
    if not valider_index(index):
        print("\nIndex de tâche invalide.")
        pause()
        return

    print("\nChoisissez la priorité : 1. Haute 2. Moyenne 3. Basse")
    priorite_choix = input("\nEntrez votre choix de priorité (1/2/3) : ").strip()
    priorite_mapping = {"1": "Haute", "2": "Moyenne", "3": "Basse"}
    priorite = priorite_mapping.get(priorite_choix, "Moyenne")
    tache = gestionnaire.marquer_tache_priorite(index, priorite)
    
    afficher_resultat(
        tache,
        "Priorité mise à jour : "
    )

    pause()


def date_echeance():
    index = demande_index()
    if not valider_index(index):
        print("\nIndex de tâche invalide.")
        pause()
        return
    
    date_echeance = input("\nEntrez la nouvelle date d'échéance (format AAAAMMJJ) : ")
    tache = gestionnaire.marquer_tache_date_echeance(index, date_echeance)

    afficher_resultat(
        tache,
        "Date d'échéance mise à jour : "
    )
    pause()


def description():
    index = demande_index()
    if not valider_index(index):
        print("\nIndex de tâche invalide.")
        pause()
        return

    description = input("\nEntrez la nouvelle description : ")
    tache = gestionnaire.marquer_tache_description(index, description)
    
    afficher_resultat(
        tache,
        "Description mise à jour : "
    )

    pause()

# Menu interactif pour gérer les tâches

actions = {
    "a" : ajouter,
    "b" : lambda: (gestionnaire.afficher_taches(), pause()),
    "c" : supprimer,    
    "d" : terminee,
    "e" : priorite,
    "f" : date_echeance,
    "g" : description
}


while True: 

    print("\n --------\n . Menu . \n --------\n") 
    print(" Bienvenue dans votre gestionnaire de tâches: ") 
    print("\n Choisissez un bouton dans le menu proposé svp :) \n") 
    print(" . a. Ajouter tâche ") 
    print(" . b. Afficher tâches ") 
    print(" . c. Supprimer tâche ") 
    print(" . d. Marquer comme terminée ") 
    print(" . e. Modifier la priorité")
    print(" . f. Modifier la date d'échéance")
    print(" . g. Modifier la description")
    print(" . h. Quitter \n") 

    choix = input("\nEntrez votre choix : ").strip().lower()

    if choix == "h":
        print("Au revoir!\n") 
        break

    action = actions.get(choix)

    if action:
        action()
    else:
        print("Choix invalide. Veuillez réessayer.")