import json
import sqlite3

connexion = sqlite3.connect("employees.db")
curseur = connexion.cursor()

table_employees = '''
CREATE TABLE IF NOT EXISTS Employees(
    id INTEGER,
    Nom TEXT,
    Prenom TEXT,
    Anciennete INTEGER,
    Fonction TEXT
)
'''
curseur.execute(table_employees)

curseur.execute("DELETE FROM Employees")

with open("employees.json", "r", encoding='utf-8') as f:
    employees = json.load(f)

for e in employees:
    curseur.execute(
        "INSERT INTO Employees (id, Nom, Prenom, Anciennete, Fonction) VALUES (?, ?, ?, ?, ?)",
        (e["id"], e["Nom"], e["Prenom"], e["Anciennete"], e["Fonction"])
    )

connexion.commit()

curseur.execute("SELECT * FROM Employees")
for row in curseur.fetchall():
    print(row)

connexion.close()
