from src.data_loader import load_all_documents
from src.web_scraper import scrape_url

# from src.embedding import EmbeddingPipeline
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

# Example usage
if __name__ == "__main__":
    # docs = load_all_documents("data")
    # chunks = EmbeddingPipeline().chunk_documents(docs)
    # chunkvectors = EmbeddingPipeline().embed_chunks(chunks)
    # print(chunkvectors)

    # Scrape web content
    web_docs = scrape_url("https://www.w3schools.com/python/")

    store = FaissVectorStore("faiss_store")
    # store.build_from_documents(docs)
    store.load()
    #  print(store.query("What is python?", top_k=3))
    rag_search = RAGSearch()
    query = "What is python?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)
