import mysql.connector
from produit import Produit
from client import Client


class MySQLDAO:
    def __init__(self, host="localhost", user="root", password="", database="boutique"):
        self.conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
        self.cur = self.conn.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS produits (id INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(100), prix DOUBLE)")
        self.cur.execute("CREATE TABLE IF NOT EXISTS clients (id INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(100), email VARCHAR(100))")
        self.conn.commit()

    def ajouter_produit(self, p):
        self.cur.execute("INSERT INTO produits (nom, prix) VALUES (%s, %s)", (p.nom, p.prix))
        self.conn.commit()

    def lister_produits(self):
        self.cur.execute("SELECT id, nom, prix FROM produits")
        return [Produit(r[1], r[2], r[0]) for r in self.cur.fetchall()]

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        self.cur.execute("UPDATE produits SET prix = %s WHERE id = %s", (nouveau_prix, id_produit))
        self.conn.commit()

    def ajouter_client(self, c):
        self.cur.execute("INSERT INTO clients (nom, email) VALUES (%s, %s)", (c.nom, c.email))
        self.conn.commit()

    def lister_clients(self):
        self.cur.execute("SELECT id, nom, email FROM clients")
        return [Client(r[1], r[2], r[0]) for r in self.cur.fetchall()]

    def rechercher_client_par_email(self, email):
        self.cur.execute("SELECT id, nom, email FROM clients WHERE email = %s", (email,))
        r = self.cur.fetchone()
        return Client(r[1], r[2], r[0]) if r else None