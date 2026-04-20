import requests as rq
import pyodbc
import os
from dotenv import load_dotenv
from deep_translator import GoogleTranslator

# carregar .env
load_dotenv()

url = "https://dummyjson.com/carts"
data = rq.get(url).json()

# pegar variáveis do .env
driver = os.getenv("DB_DRIVER")
server = os.getenv("DB_SERVER")
database = os.getenv("DB_DATABASE")
trusted = os.getenv("DB_TRUSTED_CONNECTION")

conn = pyodbc.connect(
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"Trusted_Connection={trusted};"
)

cursor = conn.cursor()

carts = data["carts"]

for cart in carts:
    pedido_id = cart["id"]
    user_id = cart["userId"]
    total = cart["total"]
    total_qtd = cart["totalQuantity"]

    cursor.execute("""
        INSERT INTO [PEDIDOS]
        (id, user_id, total, total_quantidade)
        VALUES (?, ?, ?, ?)
    """, pedido_id, user_id, total, total_qtd)

    for product in cart["products"]:
        nome_traduzido = GoogleTranslator(source='en', target='pt').translate(product["title"])

        cursor.execute("""
            INSERT INTO [ITENS_PEDIDO]
            (pedido_id, produto_id, nome_produto, preco, quantidade, total)
            VALUES (?, ?, ?, ?, ?, ?)
        """,
        pedido_id,
        product["id"],
        nome_traduzido,
        product["price"],
        product["quantity"],
        product["total"]
)

conn.commit()
conn.close()