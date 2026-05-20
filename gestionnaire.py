from tache import Tache
import json as js

class GestionnaireTaches:

    def __init__(self):
        self.taches = [] # constructeur, appelé lors de la création d'une nouvelle instance de GestionnaireTaches. self est l'objet lui-même, taches est une liste qui stocke les tâches du gestionnaire. Chaque instance de GestionnaireTaches aura sa propre liste de tâches.
        print("NOUVEAU Gestionnaire créé")
    
    def sauvegarder_taches(self):
        with open("taches.json", "w", encoding = "utf-8") as fichier:
            js.dump([tache.__dict__ for tache in self.taches], fichier, ensure_ascii = False, indent = 4) # la méthode dump() de la bibliothèque json est utilisée pour écrire les données dans un fichier JSON. [tache.__dict__ for tache in self.taches] est une liste de dictionnaires qui représente les tâches du gestionnaire. Chaque tâche est convertie en un dictionnaire en utilisant l'attribut __dict__, qui contient les attributs de l'objet Tache. Cela permet de sauvegarder les tâches dans un format JSON lisible.

    def charger_taches(self): # seulement charger les taches du fichier JSON et de les mettre dans l'instance de GestionnaireTaches qui est une liste des taches, pas de creation d'une nouvelle instance de la classe Tache, ni de marquage de tache comme terminee.
        self.taches = [] # réinitialiser la liste des tâches avant de charger les données du fichier JSON. Cela garantit que les tâches précédemment chargées sont effacées avant de charger les nouvelles tâches à partir du fichier JSON.
        try:
            with open("taches.json", "r", encoding="utf-8") as fichier:
                taches_data = js.load(fichier) # la méthode load() de la bibliothèque json est utilisée pour lire les données à partir d'un fichier JSON. taches_data est une liste de dictionnaires qui représente les tâches du gestionnaire, chargées à partir du fichier JSON.
                for tache_data in taches_data:
                    tache = Tache(tache_data["titre"]) # création d'une instance de la classe Tache en utilisant le titre de la tâche chargé à partir du fichier JSON. tache_data["titre"] accède au titre de la tâche dans le dictionnaire tache_data.
                    tache.terminee = tache_data["terminee"] # le statut de la tâche (terminée ou non) est également chargé à partir du fichier JSON et assigné à l'attribut terminee de l'objet tache.
                    self.taches.append(tache) # l'objet tache est ajouté à la liste des tâches du gestionnaire.
                    #print(f"Tâche '{tache.titre}' chargée avec succès.") # affichage d'un message de confirmation pour chaque tâche chargée avec succès, en utilisant le titre de la tâche pour identifier la tâche chargée.
        except FileNotFoundError:
            self.taches = [] # Si le fichier n'existe pas, on initialise une liste vide pour les tâches.

    def ajouter_tache(self, titre):
        titres = titre.strip().lower()
        for titre in titres.split(","): 
            nouvelle_tache = Tache(titre) # objet de la classe Tache, avec le titre donné en argument. Chaque tâche a un titre et un statut (terminée ou non).
            self.taches.append(nouvelle_tache)
            self.sauvegarder_taches()
            print(f"\nTâche '{titre}' ajoutée à la liste.")

    def afficher_taches(self):
        if not self.taches:
            print("Aucune tâche dans la liste.")
        else:
            for i, tache in enumerate(self.taches, start=1):
                print(f"{i}. {tache.afficher()}")

    def supprimer_tache(self, index):
        if 0 <= index < len(self.taches):
            tache_supprimee = self.taches.pop(index) # tache_supprimee est l'objet de la classe Tache qui a été supprimé de la liste des tâches. La méthode pop() est utilisée pour supprimer la tâche à l'index spécifié et retourner l'objet de la tâche supprimée.
            self.sauvegarder_taches() 
            print(f"Tâche '{tache_supprimee.titre}' supprimée de la liste.") # pop() est une méthode de liste qui supprime et retourne l'élément à l'index spécifié. Ici, elle est utilisée pour supprimer la tâche à l'index donné et stocker la tâche supprimée dans la variable tache_supprimee. Ensuite, le titre de la tâche supprimée est affiché dans un message de confirmation. le titre est un attribut de l'objet tache_supprimee, qui est une instance de la classe Tache.
        else:
            print("Index de tâche invalide.")
    
    def marquer_tache_terminee(self, index):
        if 0 <= index < len(self.taches):
            self.taches[index].marquer_terminee() #  appel de la méthode marquer_terminee() de la classe Tache pour marquer la tâche comme terminée.
            self.sauvegarder_taches()
            print(f"Tâche '{self.taches[index].titre}' marquée comme terminée.") # self_taches[index] est l'objet de la classe Tache à l'index spécifié. La méthode marquer_terminee() est appelée pour changer le statut de la tâche à terminée. Ensuite, le titre de la tâche marquée comme terminée est affiché dans un message de confirmation.
        else:
            print("Index de tâche invalide.")
        
    def etape_suivante(self):
        while True:
            input1 = input("\nVoulez-vous retourner au menu principal ? (y/n) :")
            if input1.lower() == "y":
                return True # sortir de fonction correctement sans sortir de boucle de programme main.py
            elif input1.lower() == "n": 
                print("Au revoir!")
                exit() # exit du l'application
            else:
                print("\nChoix invalide. Veuillez entrer 'y' pour oui ou 'n' pour non.")

