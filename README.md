# 📚 BOOK LIBRARY - DJANGO PROJECT #
## 📌 VISÃO GERAL ##

Este é um aplicativo web simples desenvolvido com Django que permite gerenciar uma biblioteca pessoal de livros.

### 🔹 O usuário pode:  ###

➤ Adicionar novos livros

➤ Visualizar todos os livros

➤ Marcar livros como lidos

➤ Deletar livros

Este projeto foi criado para praticar os fundamentos do Django e entender como backend, banco de dados e frontend se integram.

## 🚀 FUNCIONALIDADES ## 
✅ CRIAR LIVROS

📋 LISTAR TODOS OS LIVROS

🟢 MARCAR COMO LIDO

❌ DELETAR LIVROS

🎨 INTERFACE DINÂMICA COM ESTILIZAÇÃO

## 🛠️ TECNOLOGIAS UTILIZADAS ## 
🐍 PYTHON

🌐 DJANGO

🗄️ SQLITE

🎨 HTML & CSS

## 🧠 CONCEITOS APRENDIDOS ##

⚙️ Estrutura de projetos Django

📦 Apps e modularização

🗄️ Models (banco de dados)

🧩 Views (lógica de negócio)

🖥️ Templates (frontend)

🔗 Rotas (URLs)

🔄 Operações CRUD

## 📂 ESTRUTURA DO PROJETO ## 

config/                  # Diretório raiz do projeto

│
├── config/              # Pasta de configuração (Inner project folder)

│   ├── __pycache__/     # Arquivos compilados pelo Python

│   ├── __init__.py      # Torna a pasta um pacote Python

│   ├── asgi.py          # Interface de servidor assíncrono

│   ├── settings.py      # Configurações gerais do projeto (DB, Apps, etc.)

│   ├── urls.py          # Roteamento principal de URLs

│   └── wsgi.py          # Interface de servidor para deploy

│
├── library/             # Pasta do seu App (aplicativo do sistema)

│   └── (arquivos internos como models.py, views.py, etc.)

│
├── venv/                # Ambiente virtual (Virtual Environment)

│   ├── Include/
│   ├── Lib/
│   ├── Scripts/
│   └── pyvenv.cfg       # Arquivo de configuração do ambiente virtual

│
├── db.sqlite3           # Banco de dados padrão (SQLite)

├── manage.py            # Utilitário de linha de comando do Django
├── .gitignore           # Arquivo para ignorar arquivos no Git
└── README.md            # Documentação do projeto

## ⚙️ INSTALAÇÃO ##

### 🔹 1. CLONAR O REPOSITÓRIO ###

git clone https://github.com/nettolima7/book-library.git


cd book-library

### 🔹 2. CRIAR AMBIENTE VIRTUAL ###

python -m venv venv


venv\Scripts\activate


### 🔹 3. INSTALAR DEPENDÊNCIAS ###

pip install django

### 🔹 4. RODAR MIGRAÇÕES ###

python manage.py makemigrations

python manage.py migrate

### 🔹 5. INICIAR SERVIDOR ###

python manage.py runserver

🌐 Acesse no navegador:

👉 http://127.0.0.1:8000/

## 📸 SCREENSHOTS ##

<img width="1366" height="614" alt="{A6F40198-2A3F-42A6-BDD4-43DB9668A274}" src="c:\Users\otavi\OneDrive\Imagens\Capturas de tela\Captura de tela 2026-03-28 200201.png" />

## 👨‍💻 AUTORES ##

SEVERINO NETO - 01821526

OTÁVIO FELIPE - 01824140

## 📄 LICENÇA ## 

Este projeto é open-source e está disponível para fins de aprendizado.
