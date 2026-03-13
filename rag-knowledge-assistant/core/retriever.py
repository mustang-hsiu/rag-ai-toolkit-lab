import os
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter

class KnowledgeAssistant:
    def __init__(self, persist_directory="./db"):
        self.embeddings = OpenAIEmbeddings()
        self.db = Chroma(persist_directory=persist_directory, embedding_function=self.embeddings)
        self.llm = ChatOpenAI(model="gpt-4", temperature=0)

    def ask(self, query):
        print(f"Searching context for: {query}")
        docs = self.db.similarity_search(query)
        context = "\n".join([d.page_content for d in docs])
        # Simulation of RAG prompt
        return f"Response based on context: {context[:50]}..."

if __name__ == "__main__":
    # assistant = KnowledgeAssistant()
    # print(assistant.ask("Project specifics?"))
    print("RAG Assistant Logic Initialized.")
