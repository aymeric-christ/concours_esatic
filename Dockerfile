# Étape 1 : choisir l'image Python
FROM python:3.12-slim

# Étape 2 : définir le répertoire de travail
WORKDIR /app

# Étape 3 : copier les fichiers dans le conteneur
COPY . .

# Étape 4 : installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Étape 5 : exposer le port
EXPOSE 8000

# Étape 6 : lancer le serveur Django
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
