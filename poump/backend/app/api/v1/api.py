from fastapi import APIRouter

from .endpoints import posts, users, accounts, assets, logs, login, agent, content, analytics

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(posts.router, prefix="/posts", tags=["posts"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(accounts.router, prefix="/accounts", tags=["accounts"])
api_router.include_router(assets.router, prefix="/assets", tags=["assets"])
api_router.include_router(logs.router, prefix="/logs", tags=["logs"])
api_router.include_router(agent.router, prefix="/agent", tags=["agent"])
api_router.include_router(content.router, prefix="/content", tags=["content"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])