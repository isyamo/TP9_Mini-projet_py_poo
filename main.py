from produit import Produit
from client import Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO

try:
    choix_db = input("1: SQLite / 2: MySQL : ")
    dao = MySQLDAO() if choix_db == "2" else SQLiteDAO()
except Exception as e:
    print("Erreur de connexion :", e)
    exit()

while True:
    print("\n1. Ajouter produit  2. Lister produits  3. Modifier prix")
    print("4. Ajouter client   5. Lister clients   6. Chercher email  0. Quitter")
    choix = input("Choix : ")

    if choix == "1":
        nom = input("Nom : ")
        prix = float(input("Prix : "))
        dao.ajouter_produit(Produit(nom, prix, None))

    elif choix == "2":
        for p in dao.lister_produits():
            print(p)

    elif choix == "3":
        id_produit = int(input("ID produit : "))
        nouveau_prix = float(input("Nouveau prix : "))
        dao.modifier_prix_produit(id_produit, nouveau_prix)

    elif choix == "4":
        nom = input("Nom : ")
        email = input("Email : ")
        dao.ajouter_client(Client(nom, email, None))

    elif choix == "5":
        for c in dao.lister_clients():
            print(c)

    elif choix == "6":
        email = input("Email : ")
        print(dao.rechercher_client_par_email(email) or "Introuvable")

    elif choix == "0":
        break