from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, engine
from models import Base, User
from schemas import LoginRequest, TokenResponse, MatrixRequest, MatrixResponse, UserInfo
from auth import verify_password, create_access_token, get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Multiplicación de Matrices")

@app.post("/login", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == req.username).first()
    if not user or not verify_password(req.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    token = create_access_token({"sub": user.username})
    return {"access_token": token}

@app.post("/multiplica", response_model=MatrixResponse)
def multiplica(
    req: MatrixRequest,
    current_user: User = Depends(get_current_user)
):
    a, b = req.matrix_a, req.matrix_b
    if len(a[0]) != len(b):
        raise HTTPException(
            status_code=400,
            detail=f"Matrices incompatibles: A tiene {len(a[0])} columnas, B tiene {len(b)} filas"
        )
    result = [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]
    return {"result": result}

@app.get("/credenciales", response_model=UserInfo)
def credenciales(current_user: User = Depends(get_current_user)):
    return current_user

@app.get("/")
def inicio():
    return {"mensaje": "API Multiplicacion de Matrices"}