
import os
import requests
from flask import Flask, request

TOKEN = os.environ.get("BOT_TOKEN")
app = Flask(__name__)

def enviar(chat_id, texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": chat_id,
        "text": texto
    }, timeout=15)

@app.route("/", methods=["GET"])
def inicio():
    return "Shopee Divulga Bot funcionando!"

@app.route("/webhook", methods=["POST"])
def webhook():
    dados = request.json or {}
    mensagem = dados.get("message", {})
    chat = mensagem.get("chat", {})
    texto = mensagem.get("text", "")

    if not chat or not texto:
        return "ok"

    chat_id = chat["id"]

    if texto == "/start":
        enviar(chat_id, "🔥 Bem-vindo ao Shopee Divulga!\n\nUse /anuncio para criar uma divulgação.")

    elif texto.startswith("/anuncio"):
        enviar(chat_id, "🛍️ Para criar seu anúncio, envie:\n\n/produto Nome | Preço | Link")

    elif texto.startswith("/produto"):
        partes = texto.replace("/produto", "", 1).strip().split("|")

        if len(partes) == 3:
            nome, preco, link = [p.strip() for p in partes]
            anuncio = f"🔥 OFERTA SHOPEE!\n\n🛒 {nome}\n💰 {preco}\n\n👉 Confira aqui:\n{link}\n\n*Link de afiliado, se aplicável.*"
            enviar(chat_id, anuncio)
        else:
            enviar(chat_id, "Use assim:\n/produto Fone | R$ 20 | https://seulink.com")

    elif texto == "/ajuda":
        enviar(chat_id, "/start - Iniciar\n/anuncio - Criar anúncio\n/produto - Montar divulgação\n/ajuda - Ajuda")

    return "ok"
