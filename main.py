from util.redis_conf import get_redis
from controller import cliente_controller, produto_controller, pedido_controller
from fastapi import FastAPI
from middleware.rate_limiter import RateLimiter
from dotenv import load_dotenv


load_dotenv()

app = FastAPI()

redis_client = get_redis()
app.add_middleware(RateLimiter, redis_client=redis_client, max_requests=100, window_seconds=60)

app.include_router(cliente_controller.router)
app.include_router(produto_controller.router)
app.include_router(pedido_controller.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}