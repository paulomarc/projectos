"""
Script simplificado para verificar usuários e criar um admin
"""

from app import app
from models import User
from extensions import db

with app.app_context():
    print("="*60)
    print("USUÁRIOS CADASTRADOS NO SISTEMA")
    print("="*60)
    
    users = User.query.all()
    
    if users:
        print(f"\nTotal de usuários: {len(users)}\n")
        for user in users:
            admin_status = "✓ ADMIN" if user.is_admin else "✗ Normal"
            print(f"  {user.id}. {user.nome}")
            print(f"     Email: {user.email}")
            print(f"     Status: {admin_status}")
            print()
    else:
        print("\n⚠ Nenhum usuário encontrado no banco de dados!")
        print("\nPara acessar o painel admin:")
        print("1. Crie uma conta no site primeiro")
        print("2. Execute este script novamente")
        print("3. Use o script set_admin.py para tornar o usuário admin")
        print()
