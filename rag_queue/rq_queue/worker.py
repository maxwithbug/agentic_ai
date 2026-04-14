
# pip install rq redis
# export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES
# rq worker process_quarry -u redis://localhost:6379



from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI


def process_quarry(user_query: str):
    print("Processing query: ", user_query)

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_db = QdrantVectorStore.from_existing_collection(
        embedding=embedding_model,
        url="http://localhost:6333",
        collection_name="Learning RAG",
    )
    Search_results = vector_db.similarity_search(query=user_query)

    context = "\n\n\n".join(
        [
            f"page content: {result.page_content} \n page number: {result.metadata['page_label']}\nFile location: {result.metadata['source']}"
            for result in Search_results
        ]
    )

    SYSTEM_PROMPT = """

    You are a helpful assistant that helps answer questions based on the following context retrive from the pdf file. you should only answer the question based on the context provided and not use any other information. if you don't know the answer, say you don't know. always provide the page number along with the answer.
    from only from the pdf file along with the page contents and page number.

    you should only answer the question based on the context provided and not use any other information. if you don't know the answer, say you don't know. always provide the page number along with the answer.

    Context:
    {context}         

    """
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="api_key",
    )

    response = client.chat.completions.create(
        model="qwen2.5:1.5b",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.format(context=context)},
            {"role": "user", "content": user_query},
        ],
    )
    print("🤖: ", response.choices[0].message.content)
    return response.choices[0].message.content
