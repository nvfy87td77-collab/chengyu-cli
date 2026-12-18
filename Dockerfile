FROM python:3.12-slim

WORKDIR /app

# Create non-root user
RUN useradd -u 65532 -m nonroot

COPY chengyu.py web_server.py ./
COPY data/ ./data/

# Make data readable
RUN chown -R nonroot:nonroot /app

USER 65532

EXPOSE 8080

CMD ["python", "web_server.py"]
