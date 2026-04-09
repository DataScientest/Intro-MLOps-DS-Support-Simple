FROM python:3.13-slim

WORKDIR /app

# On utilise les mêmes requirements que les scripts initiaux
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie des scripts
COPY *.py ./
COPY *.sh ./
RUN chmod +x run_pipeline.sh

CMD ["./run_pipeline.sh"]
