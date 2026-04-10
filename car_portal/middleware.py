import time
import logging

logger = logging.getLogger("car_portal.request")


class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        elapsed_ms = int((time.time() - start) * 1000)
        logger.info(
            "request_completed",
            extra={
                "path": request.path,
                "method": request.method,
                "status_code": response.status_code,
                "elapsed_ms": elapsed_ms,
                "user_id": request.user.id if getattr(request, "user", None) and request.user.is_authenticated else None,
            },
        )
        return response
