from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv



load_dotenv()



embeddings = OpenAIEmbeddings()

model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)



vector_space = Chroma(
    
     persist_directory="./chroma_db_practice_v1",
     embedding_function=embeddings
)

retriever = vector_space.as_retriever(
    search_kwargs={"k": 3}
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an intelligent document assistant.

Answer ONLY using the provided context.

If the answer is not available in the context, reply exactly:
"I couldn't find this information in the provided document."

Always use the previous conversation when the user asks follow-up questions.

Document Context:
{context}
"""
        ),

        MessagesPlaceholder(variable_name="chat_history"),

        (
            "human",
            "{question}"
        )
    ]
)
parser = StrOutputParser()

chain = prompt | model | parser

chat_history = []

while True:

    query = input("You: ")

    if query.lower() in ("exit", "quit"):
        break

    docs = retriever.invoke(query)

 

        

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

   
    response = chain.invoke(
        {
            "context": context,
            "question": query,
            "chat_history" : chat_history
        }
    )

    chat_history.append(HumanMessage(content=query))
    chat_history.append(AIMessage(content=response))

    print("\nAssistant:", response)