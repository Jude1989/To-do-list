class Tache:

    def __init__(self, titre): # constructeur, appelé lors de la création d'une nouvelle tâche. self est l'objet lui-même, titre est variable attachée à l'objet chaque tâche possède son propre titre. 
        self.titre = titre
        self.terminee = False

    def marquer_terminee(self):
        self.terminee = True

    def afficher(self):
        statut = "✅" if self.terminee else "❌"
        return f"{statut} {self.titre}"
