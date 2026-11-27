class Client:
    def __init__(self, nom: str, email: str, id: int ):
        self.id = id
        self.nom = nom
        self.email = email

    def __str__(self) -> str:
        return f"\n Client avec un id={self.id}, nom={self.nom}, email={self.email}"