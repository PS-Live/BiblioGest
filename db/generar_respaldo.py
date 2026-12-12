import sqlite3
from pathlib import Path

database = Path("db.sqlite3")
output = Path("db/script.sql")

connection = sqlite3.connect(database)

try:
    objects = connection.execute("""
        SELECT type, name, sql
        FROM sqlite_master
        WHERE type IN ('table', 'index', 'view', 'trigger')
          AND name NOT LIKE 'sqlite_%'
          AND sql IS NOT NULL
        ORDER BY
            CASE type
                WHEN 'table' THEN 1
                WHEN 'view' THEN 2
                WHEN 'index' THEN 3
                WHEN 'trigger' THEN 4
            END,
            name
    """).fetchall()

    with output.open("w", encoding="utf-8") as file:
        file.write("-- BiblioGest: esquema SQL de SQLite\n")
        file.write("-- Solo estructura; no contiene registros de usuarios.\n\n")

        for object_type, name, sql in objects:
            file.write(sql + ";\n\n")

    print(f"Esquema SQL generado: {output.resolve()}")
    print(f"Objetos incluidos: {len(objects)}")
finally:
    connection.close()
