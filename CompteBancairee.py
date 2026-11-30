
# Classe CompteBancaire
class CompteBancaire:
    def __init__(self, solde_initial=0.0):
        self.__solde = solde_initial

    # Déposer de l'argent
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            print("Dépôt effectué.")
        else:
            print("Montant invalide.")

    # Retirer de l'argent
    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            print("Retrait effectué.")
        else:
            print("Fonds insuffisants ou montant invalide.")

    # Getter : consulter le solde
    def get_solde(self):
        return self.__solde


# Classe Client
class Client:
    def __init__(self, nom):
        self.nom = nom
        self.compte = CompteBancaire()

    # Afficher les informations du client
    def afficher(self):
        print(f"Client : {self.nom}, Solde : {self.compte.get_solde()}€")


# Programme principal
if __name__ == "__main__":

    # Création d'un client
    cli = Client("Yassir")

    # Dépôt de 300 €
    cli.compte.deposer(300)

    # Retrait de 50 €
    cli.compte.retirer(50)

    # Affichage du client et de son solde
    cli.afficher()
