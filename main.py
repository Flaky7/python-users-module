import uuid
from fastapi import FastAPI, HTTPException, status, Depends
from . import schemas
from . import security

# --- Base de Datos en Memoria ---
db_in_memory: dict[str, schemas.UserInDB] = {}

app = FastAPI()

# --- Endpoint de Creación de Usuario ---
@app.post(
    "/api/users", 
    response_model=schemas.UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(user_request: schemas.CreateUserRequest):
    """
    Crea un nuevo usuario.
    Las validaciones de Pydantic (email, password) se ejecutan primero.
    """
    
    # Lógica de Prueba 2 (Email Duplicado)
    if user_request.email in db_in_memory:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El email ya está en uso"
        )
    
    # Encriptar contraseña
    hashed_password = security.hash_password(user_request.password)
    
    # Crear y guardar usuario
    user_id = str(uuid.uuid4())
    user_in_db = schemas.UserInDB(
        id=user_id,
        name=user_request.name,
        email=user_request.email,
        role=user_request.role.upper(),
        hashed_password=hashed_password
    )
    
    db_in_memory[user_request.email] = user_in_db
    
    # Devolver respuesta sin contraseña (gracias a response_model)
    return user_in_db

# --- Endpoint de Login (NUEVO PARA PRUEBA 5) ---
@app.post("/api/auth/login", response_model=schemas.LoginResponse)
def login_for_access_token(request: schemas.LoginRequest):
    """
    Autentica a un usuario y devuelve un token (simulado).
    """
    
    # 1. Buscar al usuario
    user = db_in_memory.get(request.email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos"
        )
    
    # 2. Verificar la contraseña
    if not security.verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos"
        )
    
    # 3. Crear un token (simulado)
    # En una app real, aquí se genera un JWT
    access_token = f"token_simulado_para_{user.email}"
    
    return schemas.LoginResponse(access_token=access_token)