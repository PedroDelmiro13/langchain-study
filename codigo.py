from dotenv import load_dotenv
import os

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()
chave_api = os.getenv("GOOGLE_API_KEY")

mensagens = [
    SystemMessage("Traduza o texto a seguir para inglês"),
    HumanMessage("Se inscrevam no canal para aprender Python")
]

modelo = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key = chave_api)
parser = StrOutputParser()
chain = modelo | parser

# resposta = modelo.invoke(mensagens)
# texto = parser.invoke(resposta)

template_mensagem = ChatPromptTemplate.from_messages([
    ("system", "traduza o texto a seguir para {idioma}"),
    ("user", "{texto}"),
])

# print(template_mensagem.invoke({"idioma": "frânces", "texto": "say my name, Gustavo fring"}))
chain = template_mensagem | modelo | parser
# texto = chain.invoke({"idioma": "frânces", "texto": "say my name, Gustavo fring"})
# print(texto)