# 🤖 Chatbot Resumidor Inteligente com IA

Projeto desenvolvido em Python utilizando Inteligência Artificial, LangChain e integração com a API da Groq usando o modelo Llama 3.3.

O chatbot realiza buscas automáticas na Wikipedia, processa conteúdos utilizando RAG (Retrieval-Augmented Generation) e gera respostas contextualizadas com IA.

---

# 🚀 Funcionalidades

✅ Busca automática na Wikipedia  
✅ Integração com IA da Groq  
✅ Sistema RAG com LangChain  
✅ Histórico de conversa  
✅ Banco vetorial FAISS  
✅ Embeddings com HuggingFace  
✅ Tratamento de erros  
✅ Estrutura organizada para GitHub  

---

# 🛠️ Tecnologias Utilizadas

- Python
- LangChain
- Groq API
- FAISS
- HuggingFace Embeddings
- Wikipedia API
- Git e GitHub

---

# 📂 Estrutura Atual do Projeto

```txt
Chatboot-resumidor/
│
├── .github/
│
├── .env
├── .gitignore
├── LICENSE
├── README.md
├── app.py
└── requirements.txt

# 📈 Melhorias Futuras

- Interface Web com Streamlit
- Upload de PDFs
- Banco de dados
- API REST
- Deploy em nuvem
- Memória persistente

---

💻 COMO UTILIZAR O PROJETO

O chatbot pode ser executado:

✅ No computador
✅ No Google Colab

=====================================================
🖥️ OPÇÃO 1 — EXECUTAR NO COMPUTADOR
=====================================================
1️⃣ Instalar Python

Baixe o Python:

https://www.python.org/downloads/

✅ IMPORTANTE

Durante a instalação:

✔️ Marque:

Add Python to PATH

Depois clique em:

Install Now
2️⃣ Verificar instalação

Abra o terminal:

Windows:
CMD
PowerShell

Digite:

python --version

Se aparecer:

Python 3.12.0

a instalação funcionou corretamente.

3️⃣ Baixar o Projeto
Opção A — Download ZIP
Clique no botão:
Code
Clique:
Download ZIP
Extraia a pasta.
Opção B — Clonar com Git
git clone https://github.com/SEU-USUARIO/Chatboot-resumidor.git
4️⃣ Abrir a Pasta do Projeto

Abra a pasta do projeto.

Na barra de endereço digite:

cmd

Pressione ENTER.

5️⃣ Instalar Dependências

No terminal execute:

pip install -r requirements.txt
🔑 6️⃣ Criar Conta na Groq

Acesse:

https://console.groq.com

7️⃣ Criar API Key
Vá em:
API Keys
Clique:
Create API Key
Copie sua chave.
8️⃣ Configurar o Arquivo .env

Abra o arquivo:

.env

Adicione:

GROQ_API_KEY=sua_chave_aqui

Exemplo:

GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxx

⚠️ Nunca compartilhe sua chave publicamente.

▶️ 9️⃣ Executar o Chatbot

No terminal execute:

python app.py
=====================================================
☁️ OPÇÃO 2 — EXECUTAR NO GOOGLE COLAB
=====================================================
1️⃣ Abrir Google Colab

https://colab.research.google.com/

2️⃣ Criar Notebook

Clique em:

Novo Notebook
3️⃣ Instalar Bibliotecas

Na primeira célula:

!pip install langchain
!pip install langchain-community
!pip install langchain-core
!pip install langchain-groq
!pip install langchain-text-splitters
!pip install faiss-cpu
!pip install sentence-transformers
!pip install python-dotenv
!pip install requests
!pip install beautifulsoup4
!pip install lxml

Execute a célula.

4️⃣ Configurar API Key

Crie outra célula:

import os

os.environ["GROQ_API_KEY"] = "SUA_CHAVE_AQUI"
5️⃣ Copiar o Código

Crie outra célula e cole todo conteúdo do:

app.py
6️⃣ Executar o Projeto

Clique em:

▶ Executar
💬 Exemplo de Uso
Você: O que é Inteligência Artificial?

Bot: Inteligência Artificial é uma área da computação...
📌 Comandos do Sistema
Encerrar chatbot
x
Limpar histórico
limpar
Ver histórico
historico
🧠 Como o Projeto Funciona

O sistema executa as seguintes etapas:

O usuário faz uma pergunta;
O chatbot pesquisa automaticamente na Wikipedia;
O conteúdo da página é carregado;
O texto é dividido em pequenos fragmentos;
São criados embeddings vetoriais;
O FAISS encontra os trechos mais relevantes;
O contexto é enviado para a IA da Groq;
A IA gera uma resposta contextualizada.

# 📚 Objetivo Educacional

Este projeto foi desenvolvido com foco em estudos de:

- Inteligência Artificial
- Engenharia de Prompt
- LangChain
- RAG
- APIs
- Vetorização
- Estruturação de Projetos

---
# 👩‍💻 Autora

Raiane dos Santos

GitHub:
https://github.com/Raianemon19

---

# ⭐ Contribuição

Sinta-se à vontade para:
- abrir Issues;
- sugerir melhorias;
- enviar Pull Requests.

---

# 🤖 Uso de Inteligência Artificial no Projeto

Este projeto também foi desenvolvido como parte de estudos acadêmicos relacionados à:

- Inteligência Artificial
- Engenharia de Prompt
- Desenvolvimento Assistido por IA

...

---

# 📚 Contexto Acadêmico

Este repositório foi produzido como atividade acadêmica voltada ao estudo de:

- Engenharia de Prompt
- IA Generativa
- Desenvolvimento de Chatbots

...

# 📄 Licença

Este projeto está sob a licença MIT.
