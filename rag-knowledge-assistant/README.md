# RAG Knowledge Assistant

A context-aware Q&A system using **LangChain** and **ChromaDB**. This assistant retrieves information from uploaded PDF or Markdown documents to answer specific queries.

## 🏗️ Architecture
1. **Load**: Read documents using `DirectoryLoader`.
2. **Split**: Chunk documents with `RecursiveCharacterTextSplitter`.
3. **Embed**: Generate vectors with `OpenAIEmbeddings`.
4. **Retrieve**: Find top-k context using `Chroma`.
5. **Generate**: Grounded response via `ChatOpenAI`.

## ⚙️ How to Use
```bash
pip install -r requirements.txt
python core/retriever.py --query "How do RAG systems work?"
```
