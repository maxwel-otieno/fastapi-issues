from pathlib import Path
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from fastapi import Request
from fastapi.responses import Response
import time
import json
from datetime import datetime

LOG_DIR = Path("logs")
LOG_FILE = LOG_DIR / "requests.log"

LOG_DIR.mkdir(parents=True, exist_ok=True)

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        start = time.perf_counter()
        response = await call_next(request)
        
        # Format log message    
        log_entry = {
            "timestamp": datetime.now().isoformat(sep="T", timespec="seconds"),
            "method": request.method,
            "path": request.url.path,
            "query": request.url.query,
            "client_ip": request.client.host if request.client else None,
            "status_code": response.status_code,
            "process_time": f"{time.perf_counter() - start:.4f}s"
        }
        
        # Write to log file
        with open(LOG_FILE, "a") as f:
            f.write(json.dumps(log_entry) + "\n")
            
        return response

        