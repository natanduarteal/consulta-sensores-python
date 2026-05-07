import psycopg2
from psycopg2 import Error

def buscar_status_industrial(id_busca):
    # Credenciais de conexão
    config = {
        "dbname": "industria_db",
        "user": "postgres",
        "password": "senha", 
        "host": "localhost",
        "port": "5432"
    }

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cursor:
                # Query segura contra SQL Injection
                sql = "SELECT equipamento_id, status FROM sensores WHERE equipamento_id = %s"
                
                cursor.execute(sql, (id_busca,))
                resultado = cursor.fetchone()

                if resultado:
                    print(f"\n✅ EQUIPAMENTO ENCONTRADO")
                    print(f"ID: {resultado[0]}")
                    print(f"Status Atual: {resultado[1]}")
                else:
                    print(f"\n⚠️ Equipamento '{id_busca}' não localizado no sistema.")

    except Error as e:
        print(f"❌ Erro de Banco de Dados: {e}")

# Testando a consulta
if __name__ == "__main__":
    equipamento = input("Digite o ID do equipamento para consultar (ex: FORNO-01): ")
    buscar_status_industrial(equipamento)