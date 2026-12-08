
import happybase
from collections import Counter

# Connexion à HBase
connection = happybase.Connection('127.0.0.1', port=9090)

# Accès aux tables
emprunts = connection.table('emprunts')
livres = connection.table('livres')

# Compter les emprunts par livre
compteur = Counter()

for key, data in emprunts.scan(columns=['e:livre']):
    livre_id = data.get(b'e:livre')

    if livre_id:
        compteur[livre_id.decode('utf-8')] += 1

# Afficher les cinq livres les plus empruntés
print("\nTOP 5 DES LIVRES LES PLUS EMPRUNTÉS")

for livre_id, nombre in compteur.most_common(5):
    data = livres.row(livre_id.encode('utf-8'))
    titre = data.get(b'info:titre', b'Titre inconnu').decode('utf-8')

    print(f"{livre_id} | {titre} | {nombre} emprunt(s)")

connection.close()
