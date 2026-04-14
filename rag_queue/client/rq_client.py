from redis import Redis
from rq import Queue
from rq_queue.worker import process_query

queuee = Queue(connection=Redis(host="localhost", port=6379))
queuee.enqueue(process_query)
