import json
import random
from datetime import datetime, timedelta

# CONFIG
TOTAL = 1000

nomes = [
    "Carlos", "Maria", "João", "Ana", "Pedro", "Lucas",
    "Fernanda", "Juliana", "Rafael", "Bruna"
]

produtos_nomes = [
    "Notebook", "Celular", "Teclado", "Mouse", "Monitor",
    "Headset", "Cadeira Gamer", "Webcam", "Tablet", "Impressora"
]

sentimentos = ["positivo", "neutro", "negativo"]
resultados = ["aceitou", "recusou"]

base = {
    "clientes": {},
    "produtos": {},
    "estoque": {},
    "vendas": {},
    "leads": {},
    "conversas": {}
}

# CLIENTES
for i in range(1, TOTAL + 1):
    cid = f"cli_{i:04}"
    base["clientes"][cid] = {
        "id": cid,
        "nome": random.choice(nomes) + f" {i}",
        "cidade": "São Paulo"
    }

# PRODUTOS
for i in range(1, TOTAL + 1):
    pid = f"prod_{i:04}"
    preco = random.randint(50, 5000)
    base["produtos"][pid] = {
        "id": pid,
        "nome": random.choice(produtos_nomes),
        "preco": preco
    }

# ESTOQUE
for i in range(1, TOTAL + 1):
    pid = f"prod_{i:04}"
    base["estoque"][pid] = {
        "produto_id": pid,
        "quantidade": random.randint(0, 100)
    }

# VENDAS
for i in range(1, TOTAL + 1):
    vid = f"ven_{i:04}"
    cliente_id = f"cli_{random.randint(1, TOTAL):04}"
    produto_id = f"prod_{random.randint(1, TOTAL):04}"

    valor = base["produtos"][produto_id]["preco"]

    base["vendas"][vid] = {
        "id": vid,
        "cliente_id": cliente_id,
        "produto_id": produto_id,
        "valor": valor,
        "data": str(datetime.now() - timedelta(days=random.randint(0, 365)))
    }

# LEADS
for i in range(1, TOTAL + 1):
    lid = f"lead_{i:04}"
    base["leads"][lid] = {
        "id": lid,
        "nome": random.choice(nomes),
        "interesse": random.choice(produtos_nomes),
        "status": random.choice(["novo", "contato", "convertido", "perdido"])
    }

# CONVERSAS (ANÁLISE DE SENTIMENTO)
frases = [
    "Gostei muito do produto",
    "Achei caro",
    "Vou pensar e te retorno",
    "Quero fechar agora",
    "Não tenho interesse",
    "Pode me dar desconto?"
]

for i in range(1, TOTAL + 1):
    cid = f"conv_{i:04}"
    base["conversas"][cid] = {
        "id": cid,
        "lead_id": f"lead_{random.randint(1, TOTAL):04}",
        "mensagem": random.choice(frases),
        "sentimento": random.choice(sentimentos),
        "resultado": random.choice(resultados)
    }

# SALVAR ARQUIVO
with open("base_firebase.json", "w", encoding="utf-8") as f:
    json.dump(base, f, indent=2, ensure_ascii=False)

print("Base gerada com sucesso: base_firebase.json")