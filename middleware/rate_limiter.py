from fastapi import Request
from fastapi.responses import JSONResponse
import redis.asyncio as redis

class RateLimiter:
    def __init__(self, app, redis_client: redis.Redis, max_requests: int = 100, window_seconds: int = 60):
        self.app = app
        self.redis = redis_client
        self.max_requests = max_requests
        self.window_seconds = window_seconds
    
    async def __call__(self, scope, receive, send):
        if scope["type"] != 'http':
            return await self.app(scope, receive, send)
        
        request = Request(scope, receive)
        client_ip = (
            request.headers.get("X-Real-IP") or
            (request.client.host if request.client else None)
            or "unknown"
        )
        
        limiter_key = f"rate_limit:{client_ip}"
        try:
            pipe = self.redis.pipeline()
            await pipe.set(limiter_key, 0, ex=self.window_seconds, nx=True)
            await pipe.incr(limiter_key)
            _, current = await pipe.execute()
        except Exception:
            return await self.app(scope, receive, send)
            
        if current > self.max_requests:
            response_body = f"Muitas requisições! Tente novamente em {self.window_seconds} segundos! | Too Many Requests! Try again in {self.window_seconds} seconds!"
            response = JSONResponse(
                content={"detail": response_body},
                status_code=429,
                headers={"Retry-After": str(self.window_seconds)}
            )
            return await response(scope, receive, send)

        await self.app(scope, receive, send)