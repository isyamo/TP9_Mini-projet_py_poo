import sqlite3
from produit import Produit
from client import Client


class SQLiteDAO:
    def __init__(self, db="boutique.db"):
        self.conn = sqlite3.connect(db)
        self.conn.execute("CREATE TABLE IF NOT EXISTS produits (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, prix REAL)")
        self.conn.execute("CREATE TABLE IF NOT EXISTS clients (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, email TEXT)")

    def ajouter_produit(self, p):
        self.conn.execute("INSERT INTO produits (nom, prix) VALUES (?, ?)", (p.nom, p.prix))
        self.conn.commit()

    def lister_produits(self):
        rows = self.conn.execute("SELECT id, nom, prix FROM produits").fetchall()
        return [Produit(r[1], r[2], r[0]) for r in rows]

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        self.conn.execute("UPDATE produits SET prix = ? WHERE id = ?", (nouveau_prix, id_produit))
        self.conn.commit()

    def ajouter_client(self, c):
        self.conn.execute("INSERT INTO clients (nom, email) VALUES (?, ?)", (c.nom, c.email))
        self.conn.commit()

    def lister_clients(self):
        rows = self.conn.execute("SELECT id, nom, email FROM clients").fetchall()
        return [Client(r[1], r[2], r[0]) for r in rows]

    def rechercher_client_par_email(self, email):
        r = self.conn.execute("SELECT id, nom, email FROM clients WHERE email = ?", (email,)).fetchone()
        return Client(r[1], r[2], r[0]) if r else None