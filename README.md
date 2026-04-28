# 8INF957 - Programmation objet avancée - Hiver 2026 - 11
## Projet final 
    28/04/2026
    Professeur : Hamid Mcheick
    Sujet : Plateforme conteneurisée de traitement parallèle de fichiers CSV

## Membres de l'équipe
> Nicolas Taillebois & Laure Warlop

## Description
Application conteneurisée qui traite automatiquement plusieurs fichiers CSV en parallèle, calcule des statistiques et enregistre les résultats dans une base de données PostgreSQL.

**Technologies utilisées :**
- Python 3.11
- Parsl — parallélisation des traitements
- Pandas — lecture et traitement des CSV
- SQLAlchemy — connexion à la base de données
- PostgreSQL 15 — stockage des résultats
- Docker + Docker Compose — conteneurisation et orchestration


## Architecture
```
Project_Docker/
├── docker-compose.yml       # Orchestration des services
├── .gitignore
├── README.md
├── data/
│   └── input/               # Déposer les fichiers CSV ici
│       ├── file1.csv
│       ├── file2.csv
│       └── TestPOO.csv
└── backend/
    ├── Dockerfile
    ├── requirements.txt
    └── main.py              # Pipeline complet (Parsl + Pandas + SQLAlchemy)
```

**Flux de fonctionnement :**
```
Fichiers CSV (data/input/)
        ↓
Backend Python + Parsl (traitement parallèle)
        ↓
Base de données PostgreSQL (stockage des résultats)
```

## Installation des prérequis
### Docker

**Ubuntu / Debian :**
```bash
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
newgrp docker
```

**Arch Linux :**
```bash
sudo pacman -S docker docker-compose
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
newgrp docker
```

**macOS :**

Télécharger et installer [Docker Desktop](https://www.docker.com/products/docker-desktop/) — Docker Compose est inclus.

**Windows :**

Télécharger et installer [Docker Desktop](https://www.docker.com/products/docker-desktop/) — Docker Compose est inclus.

### Vérifier l'installation
```bash
docker --version
docker compose version
```

## Lancement
1. Déposer les fichiers CSV dans `data/input/`
2. Lancer l'application :
```bash
docker compose up --build
```
Le backend attend automatiquement que PostgreSQL soit prêt avant de démarrer (healthcheck).

## Relancer 
```bash
docker compose up -d
```

### Arrêt
```bash
docker compose down
```
Pour supprimer également les données PostgreSQL :
```bash
docker compose down -v
```

## Résultats
Les résultats sont stockés dans la table `resultats` de la base PostgreSQL.
Pour consulter les résultats :
```bash
docker exec -it csv_db psql -U admin -d csvdb -c "SELECT * FROM resultats;"
```

**Structure de la table :**
| Colonne | Type | Description |
|---|---|---|
| id | SERIAL | Identifiant auto |
| fichier | TEXT | Nom du fichier traité |
| moyenne | FLOAT | Moyenne de la colonne |
| vmin | FLOAT | Valeur minimale |
| vmax | FLOAT | Valeur maximale |
| mediane | FLOAT | Médiane |
| amplitude | FLOAT | Écart max - min |
| date_calcul | TIMESTAMP | Horodatage du traitement |

## Variables d'environnement
| Variable | Valeur par défaut | Description |
|---|---|---|
| CSV_INPUT_PATH | /app/data/input | Dossier des fichiers CSV |
| DB_URL | postgresql://admin:secret@db:5432/csvdb | URL de connexion PostgreSQL |

## Équipe
- **Nicolas** — Backend & traitement des données (Parsl, Pandas, SQLAlchemy)
- **Laure** — Infrastructure & orchestration (Docker, Docker Compose, PostgreSQL)

## Démonstration
![Lancement Docker](screenshots/docker-compose-up.png)
![Lancement Docker2](screenshots/docker-compose-up-2.png)
![Résultats en base](screenshots/resultats-db.png)