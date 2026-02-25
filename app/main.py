from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from .models import Message

Base.metadata.create_all(bind=engine)

app = FastAPI()

# conexão banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Chatbot com memória ativo 🚀"}

@app.post("/chat/")
def chat(user_id: str, message: str, db: Session = Depends(get_db)):

    # 1️⃣ salva mensagem do usuário
    user_msg = Message(
        user_id=user_id,
        role="user",
        content=message
    )
    db.add(user_msg)
    db.commit()

    # 2️⃣ busca histórico
    history = (
        db.query(Message)
        .filter(Message.user_id == user_id)
        .order_by(Message.id.asc())
        .all()
    )

    # 3️⃣ gerar resposta simples (simulação)
    resposta = f"Você disse {len(history)} mensagens até agora. Última: '{message}'"

    # 4️⃣ salva resposta do assistente
    bot_msg = Message(
        user_id=user_id,
        role="assistant",
        content=resposta
    )
    db.add(bot_msg)
    db.commit()

    # 5️⃣ retorna resposta
    return {"response": resposta}