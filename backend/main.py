import os
import glob
import parsl
from parsl.app.app import python_app
from parsl.configs.local_threads import config
from parsl.data_provider.files import File
from sqlalchemy import create_engine, text

# Configuration de la connexion à la BDD
# On récupère l'URL via l'environnement Docker
DB_URL = os.getenv('DB_URL', 'postgresql://admin:secret@db:5432/csvdb')

# On crée la table dans la base de données si elle n'existe pas encore
engine = create_engine(DB_URL)
with engine.connect() as conn:
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS resultats (
            id SERIAL PRIMARY KEY,
            fichier TEXT,
            moyenne FLOAT,
            vmin FLOAT,
            vmax FLOAT,
            mediane FLOAT,
            amplitude FLOAT,
            date_calcul TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """))
    conn.commit()
    print("Base de données up")

# On charge une configuration locale
parsl.load(config)

@python_app
def traiter_csv(file_path, url):
    import pandas as pd  # Imports internes nécessaires pour Parsl
    import os
    from sqlalchemy import create_engine, text

    # On récupère le fichier et on le transforme en dataframe
    df = pd.read_csv(file_path, header=None)

    # On fait les calculs
    moyenne = float(df.iloc[:, 0].mean())  # iloc[:, 0] permet de récupérer la colonne sans nom
    vmin = float(df.iloc[:, 0].min())
    vmax = float(df.iloc[:, 0].max())
    mediane = float(df.iloc[:, 0].median())
    amplitude = float(vmax-vmin)
    filename = os.path.basename(file_path)  # récupère uniquement le nom du fichier et pas le chemin entier

    # Connexion à la BDD et ajout des valeurs calculées
    engine_app = create_engine(url)
    with engine_app.connect() as con:
        query = text("INSERT INTO resultats (fichier, moyenne, vmin, vmax, mediane, amplitude) VALUES (:f, :m, :vma, :vmi, :me, :a)")
        con.execute(query, {"f": filename, "m": moyenne, "vma": vmax, "vmi": vmin, "me": mediane, "a": amplitude})  # Utilisation d'un dictionnaire pour éviter les injections SQL
        con.commit()

    return f"Succès pour {filename}: moyenne={moyenne}, valeur min={vmin}, valeur max={vmax}, médiane={mediane}, amplitude={amplitude}"


# 1. Lister tous les fichiers CSV du dossier cible
file_path = '/app/data/input/*.csv'
inputs = glob.glob(file_path)

if not inputs:
    print("Erreur : Aucun fichier trouvé dans "+file_path)
else:
    # On traite tous les csv
    taches = [traiter_csv(f, DB_URL) for f in inputs]
    for t in taches:
        t.result()  # On envoie les données dans la base
    
    print('Tous les fichiers ont été traités')
