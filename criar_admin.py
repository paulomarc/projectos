"""
Script para criar um usuário administrador diretamente
Útil quando o sistema de registro ainda não está funcionando
"""

from app import app
from models import User
from extensions import db

def criar_admin():
    """Cria um usuário administrador diretamente no banco de dados"""
    
    with app.app_context():
        print("="*60)
        print("CRIAR USUÁRIO ADMINISTRADOR")
        print("="*60)
        print()
        
        # Dados do admin
        nome = input("Nome do administrador: ").strip()
        email = input("Email: ").strip()
        senha = input("Senha: ").strip()
        
        if not nome or not email or not senha:
            print("\n✗ Todos os campos são obrigatórios!")
            return
        
        # Verifica se o email já existe
        user_existente = User.query.filter_by(email=email).first()
        if user_existente:
            print(f"\n✗ Já existe um usuário com o email '{email}'")
            
            # Pergunta se quer tornar esse usuário admin
            resposta = input("\nDeseja tornar este usuário administrador? (s/n): ").strip().lower()
            if resposta == 's':
                user_existente.is_admin = True
                db.session.commit()
                print(f"\n✓ Usuário '{user_existente.nome}' agora é administrador!")
            return
        
        # Cria novo usuário admin
        novo_admin = User(
            nome=nome,
            email=email,
            is_admin=True
        )
        novo_admin.set_senha(senha)
        
        db.session.add(novo_admin)
        db.session.commit()
        
        print("\n" + "="*60)
        print("✓ USUÁRIO ADMINISTRADOR CRIADO COM SUCESSO!")
        print("="*60)
        print(f"\nNome: {novo_admin.nome}")
        print(f"Email: {novo_admin.email}")
        print(f"Admin: Sim")
        print("\nVocê já pode fazer login no sistema e acessar /admin")
        print("="*60)

if __name__ == '__main__':
    criar_admin()
