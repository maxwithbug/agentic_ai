# uvicorn rag_queue.server_api:app --reload
import uvicorn
from rag_queue.server_api import app


def server_main():
    uvicorn.run(app, port=8000, host="0.0.0.0")


server_main()


# run iit  python -m  rag_queue.main
