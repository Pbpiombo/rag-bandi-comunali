# syntax=docker/dockerfile:1
#
# Strato sottile dell'immagine dell'app di prova (docs/piano-docker.md,
# sezione 13): codice e dati sopra lo strato pesante (docker/Dockerfile.ambiente).
#
# Si costruisce dalla radice di main (giro F1 del 10/12/2026,
# docs/piano-verso-la-demo.md, parte F; prima si costruiva dal ramo
# prova-fermata-5, decisione 3 del piano Docker). L'immagine è la stessa per
# ogni app: gli interruttori li sceglie all'avvio la variabile RAG_PROFILO
# (src/config.py, PROFILI), che passa docker/compose.yaml. Senza variabile
# gli interruttori sono quelli di main.
#
#   docker build -f docker/Dockerfile
#       --build-arg AMBIENTE=abetone-ambiente:1
#       -t abetone-prova:<commit> .
#
# Che cosa entra dal contesto: docker/Dockerfile.dockerignore (elenco di
# permessi). Mai: .env, chiavi, dati-grezzi, Chroma, .git, tests, docs.

ARG AMBIENTE=abetone-ambiente:1
FROM ${AMBIENTE}

# Fuso italiano: data_di_oggi usa date.today() (decisione 8 del piano).
# Statistiche d'uso di Streamlit e telemetria di Chroma spente. Nessuna
# sorveglianza dei file: il codice nell'immagine non cambia.
# BROWSER_SERVER_ADDRESS: senza, Streamlit (headless, indirizzo 0.0.0.0)
# chiede l'indirizzo pubblico a un servizio esterno all'avvio e nel controllo
# dell'origine dei WebSocket (giro 2). Sul server il valore diventa il nome
# pubblico, dal file di ambiente (giro 3).
ENV TZ=Europe/Rome \
    ANONYMIZED_TELEMETRY=False \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false \
    STREAMLIT_BROWSER_SERVER_ADDRESS=localhost \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_FILE_WATCHER_TYPE=none

WORKDIR /app

# Dal meno al più mutevole. SQLite si copia (decisione 2 del piano): è il
# file tracciato nel repository, lo stesso che usa oggi Streamlit.
COPY .streamlit/config.toml .streamlit/config.toml
COPY data/processed/ data/processed/
COPY data/db/comune.sqlite data/db/comune.sqlite
COPY scripts/ scripts/
COPY src/ src/
COPY app/ app/

USER app
EXPOSE 8501

# Il processo risponde (non: il motore è caricato; il motore si carica alla
# prima domanda, piano, sezione 5). L'immagine slim non ha curl.
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["python", "-c", "import sys, urllib.request; r = urllib.request.urlopen('http://127.0.0.1:8501/_stcore/health', timeout=4); sys.exit(0 if r.read() == b'ok' else 1)"]

CMD ["streamlit", "run", "app/app.py"]
