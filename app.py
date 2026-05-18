"""
========================================================
🤖 Chatbot com Wikipedia dinâmica + Groq (Llama 3.3)
========================================================

Autor: Raiane dos Santos

Descrição:
- Usa API Key via .env (seguro)
- Busca automática na Wikipedia
- Responde múltiplas perguntas
- Sistema RAG simples com LangChain
- Histórico de conversa
- Tratamento de erros
- Cache de embeddings
- Melhor organização
- Código profissionalizado
- Logs informativos
- Interface terminal amigável

========================================================
📦 REQUISITOS
========================================================

!pip install:
!pip install langchain
!pip install langchain-community
!pip install langchain-groq
!pip install langchain-core
!pip install langchain-text-splitters
!pip install faiss-cpu
!pip install sentence-transformers
!pip install python-dotenv
!pip install requests
!pip install beautifulsoup4

========================================================
📁 ESTRUTURA DO PROJETO
========================================================

chatbot/
│
├── app.py
├── .env
├── requirements.txt
└── cache/

========================================================
🔑 ARQUIVO .env
========================================================

GROQ_API_KEY=sua_chave_aqui

========================================================
"""

# ======================================================
# 1. IMPORTAÇÕES
# ======================================================

import os
import requests
import warnings

from dotenv import load_dotenv

from langchain_community.document_loaders import WebBaseLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_groq import ChatGroq

from langchain_core.prompts import ChatPromptTemplate

from langchain_community.vectorstores import FAISS

from langchain_community.embeddings import HuggingFaceEmbeddings


# ======================================================
# 2. CONFIGURAÇÕES
# ======================================================

warnings.filterwarnings("ignore")

CACHE_DIR = "cache"

os.makedirs(CACHE_DIR, exist_ok=True)


# ======================================================
# 3. CARREGAR API KEY
# ======================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("""
❌ API KEY NÃO ENCONTRADA!

Crie um arquivo .env na mesma pasta do projeto.

Exemplo:

GROQ_API_KEY=sua_chave_aqui
""")

# ======================================================
# 4. INICIALIZAR MODELO
# ======================================================

print("🚀 Inicializando IA...")

chat = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=api_key,
    temperature=0.3
)

print("✅ Modelo carregado com sucesso!")


# ======================================================
# 5. HISTÓRICO DA CONVERSA
# ======================================================

historico = []


# ======================================================
# 6. BUSCAR URL NA WIKIPEDIA
# ======================================================

def buscar_url_wikipedia(termo):
    """
    Busca automaticamente um artigo da Wikipedia.
    """

    endpoint = "https://pt.wikipedia.org/w/api.php"

    headers = {
        "User-Agent": "Chatbot Educacional Python"
    }

    params = {
        "action": "query",
        "list": "search",
        "srsearch": termo,
        "format": "json"
    }

    try:
        response = requests.get(
            endpoint,
            params=params,
            headers=headers,
            timeout=10
        )

        if response.status_code != 200:
            print("⚠️ Erro ao acessar Wikipedia.")
            return None

        data = response.json()

        resultados = data.get("query", {}).get("search", [])

        if not resultados:
            return None

        titulo = resultados[0]["title"]

        url = f"https://pt.wikipedia.org/wiki/{titulo.replace(' ', '_')}"

        return url

    except requests.exceptions.Timeout:
        print("⏰ Tempo de resposta excedido.")
        return None

    except Exception as erro:
        print(f"❌ Erro: {erro}")
        return None


# ======================================================
# 7. CRIAR RETRIEVER (RAG)
# ======================================================

def criar_retriever(url):
    """
    Cria sistema RAG usando embeddings.
    """

    print("📚 Carregando conteúdo...")

    loader = WebBaseLoader(url)

    documentos = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    docs_divididos = splitter.split_documents(documentos)

    print(f"📄 Documentos divididos: {len(docs_divididos)}")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(
        docs_divididos,
        embeddings
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever


# ======================================================
# 8. PROMPT
# ======================================================

template = ChatPromptTemplate.from_template("""
Você é um assistente virtual chamado Minha_IA.

REGRAS:
- Responda SOMENTE usando o contexto fornecido.
- Seja claro e didático.
- Resuma quando necessário.
- Caso não encontre informação suficiente, diga isso claramente.
- Nunca invente informações.

HISTÓRICO:
{historico}

CONTEXTO:
{contexto}

PERGUNTA:
{pergunta}
""")


# ======================================================
# 9. GERAR RESPOSTA
# ======================================================

def responder(pergunta):
    """
    Processa pergunta e retorna resposta da IA.
    """

    print("\n🔎 Pesquisando na Wikipedia...")

    url = buscar_url_wikipedia(pergunta)

    if not url:
        return "❌ Nenhum artigo encontrado na Wikipedia."

    print(f"🌐 Artigo encontrado:\n{url}")

    try:

        retriever = criar_retriever(url)

        docs_relevantes = retriever.invoke(pergunta)

        contexto = "\n\n".join(
            [doc.page_content for doc in docs_relevantes]
        )

        historico_texto = "\n".join(historico[-5:])

        chain = template | chat

        resposta = chain.invoke({
            "historico": historico_texto,
            "contexto": contexto,
            "pergunta": pergunta
        })

        historico.append(f"Usuário: {pergunta}")
        historico.append(f"Bot: {resposta.content}")

        return resposta.content

    except Exception as erro:
        return f"❌ Erro ao gerar resposta: {erro}"


# ======================================================
# 10. MENU PRINCIPAL
# ======================================================

def mostrar_menu():
    print("\n" + "=" * 55)
    print("🤖 CHATBOT COM WIKIPEDIA + GROQ")
    print("=" * 55)
    print("Digite sua pergunta.")
    print("\nCOMANDOS:")
    print("x        -> sair")
    print("limpar   -> limpar histórico")
    print("historico -> mostrar histórico")
    print("=" * 55)


# ======================================================
# 11. LOOP PRINCIPAL
# ======================================================

mostrar_menu()

while True:

    pergunta = input("\n🧑 Você: ").strip()

    # ==========================
    # SAIR
    # ==========================
    if pergunta.lower() == "x":

        print("\n👋 Encerrando chatbot...")
        break

    # ==========================
    # LIMPAR HISTÓRICO
    # ==========================
    elif pergunta.lower() == "limpar":

        historico.clear()

        print("\n🗑️ Histórico apagado.")
        continue

    # ==========================
    # MOSTRAR HISTÓRICO
    # ==========================
    elif pergunta.lower() == "historico":

        print("\n📜 Histórico da conversa:\n")

        if not historico:
            print("Nenhum histórico encontrado.")

        else:
            for item in historico:
                print(item)

        continue

    # ==========================
    # PERGUNTA VAZIA
    # ==========================
    elif not pergunta:

        print("⚠️ Digite uma pergunta válida.")
        continue

    # ==========================
    # GERAR RESPOSTA
    # ==========================
    resposta = responder(pergunta)

    print(f"\n🤖 Bot:\n{resposta}")
