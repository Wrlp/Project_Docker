import parsl
from parsl.app.app import python_app
from parsl.configs.local_threads import config
import glob
from parsl.data_provider.files import File
import os

# On charge une configuration locale simple (utilisant les threads)
parsl.load(config)


@python_app
def traiter_csv(inputs=[]):
    import pandas as pd  # Import interne nécessaire pour Parsl

    # On récupère le chemin du fichier depuis la liste d'inputs
    fichier = inputs[0].filepath

    df = pd.read_csv(fichier, header=None)

    # --- Vos calculs ici ---
    resultat = df.iloc[:, 0].mean()

    return f"Résultat pour {fichier}: {resultat}"


# 1. Lister tous les fichiers CSV du dossier cible
# inputs = glob.glob('../data/input/*.csv')
input_path = os.environ.get('CSV_INPUT_PATH', 'data/input')
inputs = glob.glob(f'{input_path}/*.csv')

# 2. Lancer les tâches en parallèle
taches = []
for f in inputs:
    # On transforme le chemin string en objet File Parsl
    argument_fichier = File(os.path.abspath(f))

    # Appel de l'app (ne bloque pas l'exécution)
    future = traiter_csv(inputs=[argument_fichier])
    taches.append(future)

# 3. Récupérer les résultats (attend que tout soit fini)
resultats_finaux = [t.result() for t in taches]

for r in resultats_finaux:
    print(r)
