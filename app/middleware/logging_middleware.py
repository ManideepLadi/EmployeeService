import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request

from app.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        request_id = str(uuid.uuid4())

        start = time.perf_counter()

        logger.info(
            f"[{request_id}] Started {request.method} {request.url.path}"
        )

        response = await call_next(request)

        duration = (time.perf_counter() - start) * 1000

        logger.info(
            f"[{request_id}] Completed "
            f"{response.status_code} "
            f"in {duration:.2f} ms"
        )

        response.headers["X-Request-ID"] = request_id

        return response