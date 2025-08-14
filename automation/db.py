# automation/db.py
from __future__ import annotations
import psycopg2, psycopg2.extras
from typing import List, Dict

DDL = """
CREATE TABLE IF NOT EXISTS doe_pb_registros (
  id BIGSERIAL PRIMARY KEY,
  record_key CHAR(64) NOT NULL,
  data_link TEXT,
  detail_url TEXT,
  pdf_url TEXT,
  tipo_ato VARCHAR(64),
  nome TEXT,
  matricula TEXT,
  processo TEXT,
  pagina INT,
  trecho TEXT,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);
CREATE UNIQUE INDEX IF NOT EXISTS ix_doe_pb_registros_record_key ON doe_pb_registros(record_key);
"""

def ensure_schema(conn):
    with conn, conn.cursor() as cur:
        cur.execute(DDL)

def upsert_many(conn, rows: List[Dict]):
    if not rows: 
        return
    cols = ["record_key","data_link","detail_url","pdf_url","tipo_ato","nome","matricula","processo","pagina","trecho"]
    values = [[r.get(c) for c in cols] for r in rows]
    with conn, conn.cursor() as cur:
        psycopg2.extras.execute_values(
            cur,
            f"INSERT INTO doe_pb_registros ({', '.join(cols)}) VALUES %s "
            "ON CONFLICT (record_key) DO UPDATE SET "
            "data_link=EXCLUDED.data_link, "
            "detail_url=EXCLUDED.detail_url, "
            "pdf_url=EXCLUDED.pdf_url, "
            "tipo_ato=EXCLUDED.tipo_ato, "
            "nome=EXCLUDED.nome, "
            "matricula=EXCLUDED.matricula, "
            "processo=EXCLUDED.processo, "
            "pagina=EXCLUDED.pagina, "
            "trecho=EXCLUDED.trecho, "
            "updated_at=now()",
            values,
            page_size=500
        )
