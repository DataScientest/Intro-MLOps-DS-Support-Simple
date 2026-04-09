FROM python:3.13-slim

WORKDIR /app

# On copie les requirements d'abord pour bénéficier du cache Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# On copie le code de l'API
COPY app.py .

EXPOSE 8080

# Lancement avec Uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
