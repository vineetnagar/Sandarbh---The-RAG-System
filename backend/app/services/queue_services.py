from redis import Redis
from rq import Queue

from app.core.config import settings

QUEUE_NAME = "ingestion"

_redis = Redis.from_url(settings.redis_url)
queue = Queue(QUEUE_NAME, connection=_redis)


def enqueue_ingestion(document_id: int):
    return queue.enqueue(
        "app.services.ingestion_service.process_document",
        document_id,
        job_timeout=600, 
    )