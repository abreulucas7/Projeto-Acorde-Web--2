import sqlite3

conn = sqlite3.connect("info.db")
sql_create_table_info = '''
CREATE TABLE IF NOT EXISTS info (
id INTEGER PRIMARY KEY AUTOINCREMENT,
musica Text,
artista Text,
tablatura Text,
letra Text
);
'''
conn.execute(sql_create_table_info)
conn.close()