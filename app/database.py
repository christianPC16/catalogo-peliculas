import sqlite3

DB_PATH = "catalogo.db"

def get_connection() -> sqlite3.Connection:
    """Devuelve una conexión a SQLite con filas tipo dict"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    """Crea la tabla "peliculas" si no existe"""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS peliculas (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo      TEXT    NOT NULL,
                descripcion TEXT    NOT NULL,
                categoria   TEXT    NOT NULL,
                precio      TEXT    NOT NULL
            );
        """)
        conn.commit()