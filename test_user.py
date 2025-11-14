# test_user.py (Refactorizado)
import pytest
from modelo.user import User

@pytest.fixture
def usuario_valido():
    """Fixture que crea y devuelve una instancia de User válida."""
    return User(email="test@example.com", password="passwordValido123")

def test_crear_usuario_exitosamente(usuario_valido):
    """Prueba que la fixture crea un usuario con los datos correctos."""
    assert usuario_valido.email == "test@example.com"
    assert usuario_valido.is_active == False

def test_crear_usuario_falla_con_email_invalido():
    """Prueba que el constructor lanza un ValueError si el email es inválido."""
    with pytest.raises(ValueError, match="Email no válido"):
        User(email="no-es-un-email", password="passwordValido123")

def test_crear_usuario_falla_con_password_corto():
    """Prueba que el constructor rechaza un password corto."""
    with pytest.raises(ValueError, match="El password debe tener al menos 8 caracteres"):
        User(email="test@example.com", password="corta")

def test_activar_usuario_cambia_estado(usuario_valido):
    """Prueba que el método .activate() funciona en un usuario existente."""
    # La fixture 'usuario_valido' nos da un usuario listo para usar
    assert usuario_valido.is_active == False # Verificar estado inicial
    
    usuario_valido.activate() # Llamamos al método que no existe
    
    assert usuario_valido.is_active == True # Verificamos el cambio

def test_cambiar_password_falla_si_es_corto(usuario_valido):
    """Prueba que .change_password() usa la misma validación de longitud."""
    with pytest.raises(ValueError, match="El password debe tener al menos 8 caracteres"):
        usuario_valido.change_password("nueva") # Esto es muy corto