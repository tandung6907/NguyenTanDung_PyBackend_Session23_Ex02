from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middlewares.auth_middleware import AuthenticationMiddleware
from routers import courses, health

ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.add_middleware(AuthenticationMiddleware)

app.include_router(health.router)
app.include_router(courses.router)
