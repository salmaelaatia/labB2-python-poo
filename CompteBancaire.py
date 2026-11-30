
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire
        self.__solde = solde_initial

    # Déposer de l'argent
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            print("Dépôt effectué avec succès.")
        else:
            print("Montant invalide.")

    # Retirer de l'argent
    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            print("Retrait effectué avec succès.")
        else:
            print("Fonds insuffisants ou montant invalide.")

    # Getter : lire le solde
    @property
    def solde(self):
        return self.__solde

    # Afficher le compte
    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


# Programme principal
if __name__ == "__main__":

    # Création d'un compte
    compte = CompteBancaire("Ali", 1000)

    # Dépôt
    compte.deposer(200)

    # Retrait
    compte.retirer(150)

    # Affichage du compte
    print(compte)

    # Lecture du solde
    print("Solde accessible (lecture) :", compte.solde)

    # Tentative de modification directe
    compte.solde = 500  # Provoque une AttributeError
