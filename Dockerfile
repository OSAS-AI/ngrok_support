FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Non-root user; pyngrok keeps the ngrok binary and config in ~/.config/ngrok
RUN useradd --create-home --uid 1000 app
WORKDIR /app

COPY requirements/requirements-base.txt requirements/requirements-base.txt
RUN pip install -r requirements/requirements-base.txt

USER app
# Download the ngrok agent at build time so the container does not fetch it on every start
RUN python -c "from pyngrok import ngrok; ngrok.install_ngrok()"

COPY --chown=app:app src/ src/
COPY --chown=app:app apps/ apps/

ENTRYPOINT ["python", "apps/cli/main.py"]
