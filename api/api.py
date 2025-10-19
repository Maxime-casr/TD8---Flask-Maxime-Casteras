import sqlite3
from flask import Flask, request, jsonify, render_template
import os

app = Flask(__name__)
app.config["DEBUG"] = True

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/api/v1/resources/employees/all', methods=['GET'])
def api_all():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, "../employees.db")
    connexion = sqlite3.connect(db_path)
    connexion.row_factory = sqlite3.Row
    curseur = connexion.cursor()

    curseur.execute("SELECT * FROM Employees")
    rows = curseur.fetchall()

    employees = [dict(row) for row in rows]

    connexion.close()
    return jsonify(employees)

@app.route('/api/v1/resources/employees', methods=['GET'])
def api_filter():
    import os
    import sqlite3

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, "..", "employees.db")
    connexion = sqlite3.connect(db_path)
    connexion.row_factory = sqlite3.Row
    curseur = connexion.cursor()

    query_parameters = request.args

    id = query_parameters.get('id')
    nom = query_parameters.get('Nom')
    prenom = query_parameters.get('Prenom')
    fonction = query_parameters.get('Fonction')
    anciennete = query_parameters.get('Anciennete')

    query = "SELECT * FROM Employees WHERE"
    to_filter = []

    if id:
        query += ' id=? AND'
        to_filter.append(id)
    if nom:
        query += ' Nom=? AND'
        to_filter.append(nom)
    if prenom:
        query += ' Prenom=? AND'
        to_filter.append(prenom)
    if fonction:
        query += ' Fonction=? AND'
        to_filter.append(fonction)
    if anciennete:
        query += ' Anciennete=? AND'
        to_filter.append(anciennete)

    if not (id or nom or prenom or fonction or anciennete):
        return page_not_found(404)

    query = query[:-4] + ';'

    results = curseur.execute(query, to_filter).fetchall()
    connexion.close()

    employees = [dict(row) for row in results]
    return jsonify(employees)

@app.errorhandler(404)
def page_not_found(e):
    return "<h1>404</h1><p>The resource could not be found.</p>", 404



if __name__ == '__main__':
    app.run()
    
