"""
Script para adicionar a coluna is_admin à tabela de usuários
Execute este script para atualizar o banco de dados
"""

from app import app
from extensions import db
import sqlite3

def migrate_database():
    """Adiciona a coluna is_admin se ela não existir"""
    
    db_path = 'instance/bookstore.db'
    
    try:
        # Conecta ao banco de dados SQLite
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Verifica se a coluna já existe
        cursor.execute("PRAGMA table_info(user)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'is_admin' not in columns:
            print("➜ Adicionando coluna 'is_admin' à tabela 'user'...")
            cursor.execute("ALTER TABLE user ADD COLUMN is_admin BOOLEAN DEFAULT 0")
            conn.commit()
            print("✓ Coluna 'is_admin' adicionada com sucesso!")
        else:
            print("✓ Coluna 'is_admin' já existe no banco de dados.")
        
        # Verifica se a coluna ativo existe na tabela livro
        cursor.execute("PRAGMA table_info(livro)")
        columns_livro = [column[1] for column in cursor.fetchall()]
        
        if 'ativo' not in columns_livro:
            print("➜ Adicionando coluna 'ativo' à tabela 'livro'...")
            cursor.execute("ALTER TABLE livro ADD COLUMN ativo BOOLEAN DEFAULT 1")
            conn.commit()
            print("✓ Coluna 'ativo' adicionada com sucesso!")
        else:
            print("✓ Coluna 'ativo' já existe na tabela 'livro'.")
        
        conn.close()
        print("\n" + "="*50)
        print("✓ Migração concluída com sucesso!")
        print("="*50)
        
    except sqlite3.Error as e:
        print(f"✗ Erro ao migrar banco de dados: {e}")
    except Exception as e:
        print(f"✗ Erro inesperado: {e}")

if __name__ == '__main__':
    print("="*50)
    print("MIGRAÇÃO DE BANCO DE DADOS")
    print("="*50)
    print()
    
    migrate_database()
