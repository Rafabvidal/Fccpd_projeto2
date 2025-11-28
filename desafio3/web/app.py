import os
import time
from flask import Flask, jsonify
import psycopg2
import redis

app = Flask(__name__)

PG_HOST = os.getenv("POSTGRES_HOST", "db")
PG_DB = os.getenv("POSTGRES_DB", "desafio3_db")
PG_USER = os.getenv("POSTGRES_USER", "rafae")
PG_PASSWORD = os.getenv("POSTGRES_PASSWORD", "admin")
REDIS_HOST = os.getenv("REDIS_HOST", "cache")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

def get_pg_connection():
  return psycopg2.connect(
      host=PG_HOST,
      dbname=PG_DB,
      user=PG_USER,
      password=PG_PASSWORD,
  )

def get_redis_client():
  return redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

@app.route("/")
def index():
  try:
    conn = get_pg_connection()
    cur = conn.cursor()
    cur.execute("""
      CREATE TABLE IF NOT EXISTS visitas (
        id SERIAL PRIMARY KEY,
        criado_em TIMESTAMP DEFAULT NOW()
      );
    """)
    conn.commit()

    cur.execute("INSERT INTO visitas DEFAULT VALUES;")
    conn.commit()

    cur.execute("SELECT COUNT(*) FROM visitas;")
    total_visitas = cur.fetchone()[0]

    cur.close()
    conn.close()
    pg_status = f"OK - total de registros na tabela visitas: {total_visitas}"
  except Exception as e:
    pg_status = f"ERRO ao conectar no Postgres: {e}"

  try:
    r = get_redis_client()
    redis_counter = r.incr("contador_visitas")
    redis_status = f"OK - contador_visitas no Redis: {redis_counter}"
  except Exception as e:
    redis_status = f"ERRO ao conectar no Redis: {e}"

  return jsonify({
      "mensagem": "Desafio 3 - Docker Compose Orquestrando Serviços",
      "postgres": pg_status,
      "redis": redis_status
  })

@app.route("/health")
def health():
  return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
  time.sleep(3)
  app.run(host="0.0.0.0", port=5000)
