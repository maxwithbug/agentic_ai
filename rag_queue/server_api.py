from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file


from fastapi import FastAPI, Query
from .client.rq_client import queuee
from .rq_queue.worker import process_quarry
import uvicorn

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}


# we are making queue for the chat endpoint, which will take the user query and process it using the process_query function in the worker.py file. we are using the rq library to create a queue and enqueue the process_query function with the user query as an argument. we are also returning the job id and status of the job to the user.
@app.post("/chat")
def chat(query: str = Query(..., description="The query to process by the user")):
    job = queuee.enqueue(process_quarry, user_query=query)
    return {"job_id": job.id, "status": "queued"}


@app.get("/job_status")
def get_result(
    job_id: str = Query(..., description="The job id to get the result for JOB ID ")
):
    job = queuee.fetch_job(job_id=job_id)
    results = job.return_value()
    return {"result": results}


def server_main():
    uvicorn.run(app, port=8000, host="0.0.0.0")


server_main()
