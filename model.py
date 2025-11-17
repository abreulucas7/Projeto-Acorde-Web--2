import sqlite3

def adicionar_musica(musica, artista, tablatura, letra):
    with sqlite3.connect("info.db") as conn:
        sql_insert_info = '''
        INSERT INTO info (musica, artista, tablatura, letra)
        VALUES (?, ?, ?, ?)
        '''
        conn.execute(sql_insert_info, (musica, artista, tablatura, letra))


def listar_musicas():
    with sqlite3.connect("info.db") as conn:
        sql_listar_info = '''
        SELECT musica, artista, tablatura, letra
        FROM info
        '''
        cur = conn.cursor()        
        cur.execute(sql_listar_info)        
        return cur.fetchall() 
    

def listar_musicas2():
    with sqlite3.connect("info.db") as conn:
        sql_listar_info2 = '''
        SELECT musica
        FROM info
        '''
        cur = conn.cursor()        
        cur.execute(sql_listar_info2)        
        return cur.fetchall() 
    
