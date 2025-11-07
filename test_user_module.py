import pytest
from fastapi.testclient import TestClient
from src.main import app, db_in_memory 
from src.security import hash_password # Necesitamos esto para el setup del login
from src.schemas import UserInDB # Importamos el schema para el setup

# --- Configuración de Pytest ---
client = TestClient(app)

@pytest.fixture(autouse=True)
def clean_db_after_each_test():
    """Limpia la BD en memoria antes de cada prueba."""
    db_in_memory.clear()
    yield
    db_in_memory.clear()

# --- Pruebas de Creación de Usuario (4) ---

def test_create_user_fails_with_invalid_email():
    """Prueba 1: Validación - Email con formato incorrecto"""
    user_data = {
        "name": "Usuario Prueba",
        "email": "email-invalido", # El error
        "password": "passwordLargo123",
        "role": "CLIENT"
    }
    response = client.post("/api/users", json=user_data)
    assert response.status_code == 422
    assert "email" in response.text 

def test_create_user_fails_with_short_password():
    """Prueba (Extra): Validación - Contraseña muy corta"""
    user_data = {
        "name": "Usuario Prueba",
        "email": "valido@test.com",
        "password": "1234", # El error
        "role": "CLIENT"
    }
    response = client.post("/api/users", json=user_data)
    assert response.status_code == 422
    assert "password" in response.text

def test_create_user_fails_with_duplicate_email():
    """Prueba 2: Lógica de Negocio - Email duplicado"""
    # 1. Preparación
    user_data = {
        "name": "Primer Usuario",
        "email": "duplicado@test.com",
        "password": "passwordLargo123",
        "role": "CLIENT"
    }
    client.post("/api/users", json=user_data) # Crear el primero

    # 2. Acción
    user_data_2 = {
        "name": "Segundo Usuario",
        "email": "duplicado@test.com", # El duplicado
        "password": "passwordLargo456",
        "role": "ADMIN"
    }
    second_response = client.post("/api/users", json=user_data_2)

    # 3. Verificación
    assert second_response.status_code == 409
    assert "El email ya está en uso" in second_response.text

def test_create_user_happy_path_hides_password():
    """Prueba 3: Seguridad - La respuesta no debe incluir la contraseña"""
    user_data = {
        "name": "Usuario Valido",
        "email": "valido@test.com",
        "password": "passwordLargo123",
        "role": "CLIENT"
    }
    response = client.post("/api/users", json=user_data)
    
    # Verificación de Éxito
    assert response.status_code == 201 
    
    # Verificación de Seguridad
    response_data = response.json()
    assert "id" in response_data
    assert "password" not in response_data
    assert "hashed_password" not in response_data

# --- PRUEBA 5: Login de Usuario ---

def test_login_user_happy_path():
    """Prueba 5: Autenticación - Login Exitoso"""
    
    # 1. Preparación (TDD - Paso ROJO):
    # Necesitamos crear un usuario directamente en la "BD"
    # para poder probar el login.
    test_email = "login@test.com"
    test_password = "passwordSuperSeguro123"
    hashed_pass = hash_password(test_password)
    
    # Usamos el schema UserInDB para simular el objeto de la BD
    db_in_memory[test_email] = UserInDB(
        id="user-login-id",
        name="Usuario Login",
        email="login@test.com",
        role="CLIENT",
        hashed_password=hashed_pass
    )

    # 2. Datos (Request de Login)
    login_data = {
        "email": test_email,
        "password": test_password
    }

    # 3. Acción (TDD - Paso VERDE):
    # Llamar al nuevo endpoint /api/auth/login
    response = client.post("/api/auth/login", json=login_data)

    # 4. Verificación
    assert response.status_code == 200
    response_data = response.json()
    assert "access_token" in response_data
    assert response_data["token_type"] == "bearer"