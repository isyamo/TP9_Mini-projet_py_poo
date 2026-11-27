class Produit:
    def __init__(self, nom: str, prix: float, id: int):
        self.id = id
        self.nom = nom
        self.prix = prix

    def __str__(self) -> str:
        return f"\n Produit avec un  id={self.id}, nom={self.nom}, prix={self.prix:.2f}"