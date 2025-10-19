import json

employees = [
    {
        'id': 0,
        'Nom': 'Dupont',
        'Prenom': 'Jean',
        'Fonction': 'Developpeur',
        'Anciennete': 5
    },
    {
        'id': 1,
        'Nom': 'Durand',
        'Prenom': 'Elodie',
        'Fonction': 'Directrice Commerciale',
        'Anciennete': 4
    },
    {
        'id': 2,
        'Nom': 'Lucas',
        'Prenom': 'Jeremie',
        'Fonction': 'DRH',
        'Anciennete': 4
    }
]

with open("employees.json", "w", encoding='utf-8') as f:
    json.dump(employees, f, indent=4, ensure_ascii=False)
