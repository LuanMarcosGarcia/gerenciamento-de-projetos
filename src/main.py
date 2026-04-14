from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.core.database import create_all_tables
from src.core.config import get_settings
from src.api.v1.routers.auth import router as auth_router

settings = get_settings()

app = FastAPI(title="Gerenciamento de Projetos API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)


@app.on_event("startup")
async def on_startup():
    create_all_tables()
    print("Tabelas criadas com sucesso!")


@app.get("/")
async def root():
    return {"message": "Bem-vindo à API de Gerenciamento de Projetos!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
