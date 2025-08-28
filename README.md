# Ingestão e Busca Semântica com LangChain e Postgres

Este projeto demonstra como criar um sistema de ingestão e busca semântica de documentos PDF usando LangChain, PostgreSQL com pgVector e OpenAI.

## Tecnologias

- **Linguagem:** Python
- **Framework:** LangChain
- **Banco de dados:** PostgreSQL + pgVector
- **Execução do banco de dados:** Docker & Docker Compose
- **Modelo de embeddings:** `text-embedding-3-small`
- **Modelo de LLM para responder:** `gpt-4-turbo`

## Estrutura do Projeto

```
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── src/
│   ├── ingest.py
│   ├── search.py
│   ├── chat.py
├── document.pdf
└── README.md
```

## Pré-requisitos

- Docker e Docker Compose instalados
- Python 3.9+
- Conta na OpenAI com uma API Key

## Como Executar

1. **Clone o repositório:**

   ```bash
   git clone <url-do-repositorio>
   cd <nome-do-repositorio>
   ```

2. **Crie e ative um ambiente virtual:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente:**

   - Renomeie o arquivo `.env.example` para `.env`.
   - Adicione sua OpenAI API Key e a string de conexão do banco de dados no arquivo `.env`:

     ```
     GOOGLE_API_KEY=sua-api-key-da-openai
     DB_CONNECTION_STRING="postgresql+psycopg2://user:password@localhost:5432/vectordb"
     ```

5. **Suba o banco de dados:**

   ```bash
   docker compose up -d
   ```

6. **Execute a ingestão do PDF:**

   - Coloque o arquivo PDF que deseja ingerir na raiz do projeto com o nome `document.pdf`.

   ```bash
   python src/ingest.py
   ```

7. **Inicie o chat:**

   ```bash
   python src/chat.py
   ```

   Agora você pode fazer perguntas sobre o conteúdo do PDF no terminal. Para sair, digite `exit` ou `quit`.
