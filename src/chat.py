import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser
from search import search_documents

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables.")

# Inicia a LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=google_api_key)

# Define o tamplate
prompt_template = """
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=prompt_template,
)

# Cria o processo de chain
chain = prompt | llm | StrOutputParser()

def main():
    """
    Função principal que roda o chat
    """
    print("Faça sua pergunta:")
    while True:
        question = input("PERGUNTA: ")
        if question.lower() in ["exit", "quit"]:
            break

        # procura documentos relevantes
        search_results = search_documents(question)

        # concatena o conteudo do documento
        context = "\n".join([doc.page_content for doc, score in search_results])

        # Invoca o chain com o processamento
        answer = chain.invoke({"context": context, "question": question})

        print(f"RESPOSTA: {answer}")

if __name__ == "__main__":
    main()
main()
