import sys

from redis import Redis
from rq import SimpleWorker, Worker

from app.core.config import settings
from app.services.queue_services import QUEUE_NAME


def main() -> None:
    connection = Redis.from_url(settings.redis_url)
    worker_class = SimpleWorker if sys.platform == "win32" else Worker
    worker = worker_class([QUEUE_NAME], connection=connection)
    worker.work()


if __name__ == "__main__":
    main()