import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
import names

pasta_datasets = Path(__file__).parent / "datasets"
pasta_datasets.mkdir(parents=True, exist_ok=True)

LOJAS = [
    {"estado": "SP", "cidade": "São Paulo",
     "vendedores": ["Ana Carolina", "Vera Lucia"]},
    {"estado": "MG", "cidade": "Patrocinio",
     "vendedores": ["Milena Chacon", "Julia Silveira"]},
    {"estado": "PR", "cidade": "Curitiba",
     "vendedores": ["Matheus Aquino", "Georgian Arrasca"]},
    {"estado": "RS", "cidade": "Porto Alegre",
     "vendedores": ["Elizeo Alves", "Miguelito José"]},
    {"estado": "BA", "cidade": "Porto Seguro",
     "vendedores": ["Miguel Fernando", "Lucas Beltran"]}
]

PRODUTOS = [
    {"nome": "Smartphone Samsung Galaxy", "id": 0, "preço": 2500},
    {"nome": "Tablet Samsung FX", "id": 1, "preço": 4500},
    {"nome": "Iphone Pro Max", "id": 2, "preço": 8500},
    {"nome": "Geladeira Eletrolux", "id": 3, "preço": 15000}
]

FORMA_PAGTO = ["cartão de credito", "boleto", "pix", "dinheiro"]
GENERO_CLIENTES = ["male", "female"]

compras = []

for _ in range(2000):
    loja = random.choice(LOJAS)
    vendedor = random.choice(loja["vendedores"])
    produto = random.choice(PRODUTOS)
    
    hora_compra = datetime.now() - timedelta(
        days=random.randint(1, 365),
        hours=random.randint(-5, 5),
        minutes=random.randint(-30, 30)
    )

    genero_cliente = random.choice(GENERO_CLIENTES)
    nome_cliente = names.get_full_name(genero_cliente)
    forma_pagto = random.choice(FORMA_PAGTO)

    compras.append({
        "data": hora_compra,
        "id_compra": 0,
        "loja": loja["cidade"],
        "vendedor": vendedor,
        "produto": produto["nome"],
        "cliente_nome": nome_cliente,
        "cliente_genero": genero_cliente.replace("female", "feminino").replace("male", "masculino"),
        "forma_pagto": forma_pagto
    })

df_compras = pd.DataFrame(compras).set_index("data").sort_index()
df_compras["id_compra"] = [i for i in range(len(df_compras))]

df_lojas = pd.DataFrame(LOJAS)
df_produtos = pd.DataFrame(PRODUTOS)

print(df_lojas)
print(df_produtos)

df_compras.to_csv(pasta_datasets / "compras.csv", sep=";", decimal=",")
df_lojas.to_csv(pasta_datasets / "lojas.csv", sep=";", decimal=",")
df_produtos.to_csv(pasta_datasets / "produtos.csv", sep=";", decimal=",")

df_compras.to_excel(pasta_datasets / "compras.xlsx")
df_lojas.to_excel(pasta_datasets / "lojas.xlsx")
df_produtos.to_excel(pasta_datasets / "produtos.xlsx")


