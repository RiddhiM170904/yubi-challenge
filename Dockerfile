FROM python:3.11.11-slim-bookworm
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src
COPY src ./src
COPY tests ./tests
RUN PYTHONPATH=/app/src python -m unittest discover -s tests
CMD ["python", "src/cli.py", "--days", "504", "--seed", "7"]
