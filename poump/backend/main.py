from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import asyncio

from app.api.v1.api import api_router
from app.core.config import settings
from app.services.agent.scheduler import scheduler, start_scheduler
from app.services.social.keep_alive import KeepAlivePinger

# Keep-alive mechanism
keep_alive_pinger = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting up...")
    start_scheduler()

    # Initialize and start the keep-alive pinger
    global keep_alive_pinger
    if settings.KEEP_ALIVE_ENDPOINT:
        keep_alive_pinger = KeepAlivePinger(
            endpoint=settings.KEEP_ALIVE_ENDPOINT,
            interval_minutes=settings.KEEP_ALIVE_PING_INTERVAL
        )
        asyncio.create_task(keep_alive_pinger.start())
        print(f"Keep-alive pinger started for endpoint: {settings.KEEP_ALIVE_ENDPOINT}")

    yield

    # Shutdown
    print("Shutting down...")
    if scheduler.running:
        scheduler.shutdown()
    if keep_alive_pinger and keep_alive_pinger.is_running():
        await keep_alive_pinger.stop()
        print("Keep-alive pinger stopped.")


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

# CORS Middleware
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_V1_STR)

# Serve static files from the 'public' directory, which will contain the Next.js build
app.mount("/_next/static", StaticFiles(directory="public/static"), name="static")
app.mount("/", StaticFiles(directory="public", html=True), name="public")


@app.get("/api/health")
def read_root():
    """Health check endpoint."""
    return {"status": "ok"}