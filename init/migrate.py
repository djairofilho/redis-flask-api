import sqlite3
import os

# Criar ou conectar ao banco de dados
db_path = './storage.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Ler e executar o schema.sql
schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
with open(schema_path, 'r', encoding='utf-8') as f:
    schema_sql = f.read()
    cursor.executescript(schema_sql)

# Commit das mudanças
conn.commit()

print(f"Banco de dados criado/atualizado em: {os.path.abspath(db_path)}")
print(f"Schema aplicado de: {os.path.abspath(schema_path)}")

# Fechar conexão
conn.close()
