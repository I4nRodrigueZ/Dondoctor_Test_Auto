from sqlalchemy import create_engine, text
import json
from pathlib import Path

DB_URL = json.loads(Path("config.json").read_text(encoding="utf-8"))["db_url"]

_engine = create_engine(DB_URL, pool_pre_ping=True)

def get_datos_por_id(id_: int) -> dict:
    sql = text("SELECT * FROM data WHERE id = :id")
    with _engine.begin() as conn:
        row = conn.execute(sql, {"id": id_}).mappings().first()
        return dict(row) if row else None