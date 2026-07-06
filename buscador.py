#!/usr/bin/env python3
import sqlite3
import sys
import os
DB_PATH = os.path.expanduser("~/mis_comandos/mi_beargistro.db")
def iniciar_db():
        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS fishmando (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    comando TEXT NOT NULL);
                       ''')
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS khace(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    comando_id INTEGER NOT NULL,
                    descripcion TEXT,
                    FOREIGN KEY (comando_id) REFERENCES fishmando(id) ON DELETE CASCADE);
                       ''')
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS sucyp(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    comando_id INTEGER NOT NULL,
                    sugerencia TEXT,
                    FOREIGN KEY (comando_id) REFERENCES fishmando(id) ON DELETE CASCADE);
                    ''')
        conexion.commit()
        conexion.close()
        
