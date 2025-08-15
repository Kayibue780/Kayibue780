#!/usr/bin/env python3
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / 'brightmart.db'
SCHEMA_SQL = (ROOT / 'schema.sql').read_text(encoding='utf-8')
SEED_SQL = (ROOT / 'seed_data.sql').read_text(encoding='utf-8')


def execute_script(connection: sqlite3.Connection, script: str) -> None:
	cursor = connection.cursor()
	cursor.executescript(script)
	connection.commit()


def main() -> None:
	print(f'Creating/initializing database at: {DB_PATH}')
	with sqlite3.connect(DB_PATH) as conn:
		conn.execute('PRAGMA foreign_keys = ON;')
		execute_script(conn, SCHEMA_SQL)
		execute_script(conn, SEED_SQL)
	print('Database initialized with schema and seed data.')


if __name__ == '__main__':
	main()