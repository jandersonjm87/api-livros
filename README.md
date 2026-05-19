# 📚 Minha Estante Virtual — API REST

API REST para gerenciar minha lista de leituras, desenvolvida com **FastAPI** e **SQLite**.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-green?logo=fastapi)
![SQLite](https://img.shields.io/badge/Banco-SQLite-lightblue?logo=sqlite)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen)

---

## 💡 Sobre o projeto

Criei essa API pra organizar minha estante de livros de forma prática. Com ela consigo cadastrar livros, acompanhar o que estou lendo, o que já finalizei e o que ainda quero ler — tudo via API REST com banco de dados real.

Os três primeiros livros já vêm cadastrados por padrão, pois fazem parte da minha estante pessoal:

| Livro | Autor | Status |
|---|---|---|
| Ponto de Inflexão | Flavio Augusto | ✅ Finalizado |
| Entendendo Algoritmos | Aditya Y. Bhargava | ✅ Finalizado |
| Lógica de Programação | Gley Fabiano Cardoso Xavier | 📖 A ler |

---

## 🚀 Funcionalidades

- ✅ Cadastrar livros com título, autor, status e avaliação
- ✅ Listar toda a estante
- ✅ Filtrar por status (nao_lido, lendo, finalizado)
- ✅ Buscar livro por ID
- ✅ Atualizar informações (ex: marcar como lendo ou finalizado)
- ✅ Avaliar livros com nota de 1 a 5
- ✅ Remover livros da estante
- ✅ Documentação interativa automática via Swagger UI

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| [FastAPI](https://fastapi.tiangolo.com/) | Framework para construção da API |
| [Uvicorn](https://www.uvicorn.org/) | Servidor ASGI |
| [Pydantic](https://docs.pydantic.dev/) | Validação de dados |
| [SQLite](https://www.sqlite.org/) | Banco de dados local |

---

## 📁 Estrutura do projeto

```
api-livros/
│
├── app/
│   ├── main.py          # Ponto de entrada da aplicação
│   ├── database.py      # Conexão e criação do banco de dados
│   ├── schemas.py       # Modelos de validação (Pydantic)
│   ├── crud.py          # Operações no banco (Create/Read/Update/Delete)
│   └── routers/
│       └── livros.py    # Endpoints da API
│
├── requirements.txt
└── README.md
```

---

## ▶️ Como rodar

### 1. Clone o repositório
```bash
git clone https://github.com/janderson-maciel/api-livros.git
cd api-livros
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Rode a API
```bash
uvicorn app.main:app --reload
```

### 5. Acesse a documentação
👉 **http://localhost:8000/docs**

---

## 📡 Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `GET` | `/` | Verifica se a API está no ar |
| `POST` | `/livros/` | Cadastra um novo livro |
| `GET` | `/livros/` | Lista toda a estante |
| `GET` | `/livros/?status=finalizado` | Filtra por status |
| `GET` | `/livros/{id}` | Busca um livro pelo ID |
| `PATCH` | `/livros/{id}` | Atualiza informações do livro |
| `DELETE` | `/livros/{id}` | Remove um livro da estante |

---

## 💡 Exemplos de uso

### Cadastrar um livro
```bash
curl -X POST "http://localhost:8000/livros/" \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Clean Code", "autor": "Robert C. Martin", "status": "nao_lido"}'
```

### Marcar como lendo
```bash
curl -X PATCH "http://localhost:8000/livros/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "lendo"}'
```

### Finalizar e avaliar
```bash
curl -X PATCH "http://localhost:8000/livros/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "finalizado", "avaliacao": 5}'
```

### Ver só os finalizados
```bash
curl "http://localhost:8000/livros/?status=finalizado"
```

---

## 👨‍💻 Autor

**Janderson Maciel Alves da Silva**
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Janderson-blue?logo=linkedin)](https://linkedin.com/in/janderson-maciel-1791872b1)

---

## 📄 Licença

Este projeto está sob a licença MIT.
