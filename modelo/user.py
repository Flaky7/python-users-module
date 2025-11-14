# modelo/user.py (Refactorizado)
import re

class User:
    EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    MIN_PASSWORD_LENGTH = 8

    def __init__(self, email, password):
        if not re.match(self.EMAIL_REGEX, email):
            raise ValueError("Email no válido")
        
        # --- Refactorizado ---
        User._validate_password_strength(password)
        # ---------------------
        
        self.email = email
        self._password = password
        self.is_active = False

    @staticmethod
    def _validate_password_strength(password):
        """Método centralizado para validar la fortaleza del password."""
        if len(password) < User.MIN_PASSWORD_LENGTH:
            raise ValueError(f"El password debe tener al menos {User.MIN_PASSWORD_LENGTH} caracteres")

    def activate(self):
        """Activa el usuario."""
        self.is_active = True
    
    def change_password(self, new_password):
        """Cambia el password del usuario."""
        # --- Refactorizado ---
        User._validate_password_strength(new_password)
        # ---------------------
        
        self._password = new_password