# Image de base Python légère
FROM python:3.11-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Copier et installer les dépendances en premier
# (optimise le cache Docker : ne réinstalle que si
#  requirements.txt change)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier tout le code source dans le conteneur
COPY . .

# Commande lancée au démarrage du conteneur
CMD ["python", "main.py"]