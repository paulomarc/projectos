# Este arquivo marca a pasta routes como um pacote Python
# Permite importar módulos da pasta routes

from .main import main_bp
from .auth import auth_bp

__all__ = ['main_bp', 'auth_bp']