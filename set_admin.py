"""
Script para tornar um usuário administrador
Execute este script para definir um usuário como admin
"""

from app import app
from models import User
from extensions import db

def set_admin(email):
    """Define um usuário como administrador pelo email"""
    with app.app_context():
        user = User.query.filter_by(email=email).first()
        
        if user:
            user.is_admin = True
            db.session.commit()
            print(f"✓ Usuário {user.nome} ({user.email}) agora é administrador!")
        else:
            print(f"✗ Usuário com email '{email}' não encontrado.")
            print("\nUsuários disponíveis:")
            users = User.query.all()
            for u in users:
                print(f"  - {u.nome} ({u.email})")

if __name__ == '__main__':
    print("=" * 50)
    print("DEFINIR USUÁRIO COMO ADMINISTRADOR")
    print("=" * 50)
    
    email = input("\nDigite o email do usuário: ").strip()
    
    if email:
        set_admin(email)
    else:
        print("Email não pode estar vazio!")
