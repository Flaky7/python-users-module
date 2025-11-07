from pydantic import BaseModel, EmailStr, Field

# --- DTOs para Creación de Usuario ---

class CreateUserRequest(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8, description="La contraseña debe tener al menos 8 caracteres")
    role: str

class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str

class UserInDB(UserResponse):
    hashed_password: str

# --- DTOs para Login (NUEVO PARA PRUEBA 5) ---

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"