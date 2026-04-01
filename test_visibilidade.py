"""
Script de Teste para o Sistema de Visibilidade de Livros

Este script:
1. Adiciona livros de exemplo ao banco de dados
2. Configura alguns como bestsellers
3. Verifica se aparecem corretamente nas consultas
"""

from app import app, db
from models import Livro
from datetime import datetime, timedelta

def limpar_livros_teste():
    """Remove livros de teste anteriores"""
    with app.app_context():
        # Remove apenas livros de teste (você pode ajustar este critério)
        Livro.query.filter(Livro.titulo.like('%[TESTE]%')).delete()
        db.session.commit()
        print("✅ Livros de teste anteriores removidos")

def adicionar_livros_exemplo():
    """Adiciona livros de exemplo para teste"""
    
    livros_exemplo = [
        {
            'titulo': 'Harry Potter e a Pedra Filosofal',
            'autor': 'J.K. Rowling',
            'categoria': 'Fantasia',
            'preco': 45.90,
            'preco_original': 59.90,
            'avaliacao': 4.9,
            'num_avaliadores': 1250,
            'descricao': 'O primeiro livro da saga mágica que conquistou o mundo.',
            'imagem_url': 'https://images.unsplash.com/photo-1621351183012-e2f9972dd9bf?w=300&h=400&fit=crop',
            'estoque': 25,
            'bestseller': True,
            'promocao': True,
            'ativo': True
        },
        {
            'titulo': 'O Senhor dos Anéis: A Sociedade do Anel',
            'autor': 'J.R.R. Tolkien',
            'categoria': 'Fantasia',
            'preco': 52.90,
            'preco_original': None,
            'avaliacao': 5.0,
            'num_avaliadores': 2100,
            'descricao': 'A épica jornada pela Terra Média começa aqui.',
            'imagem_url': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=300&h=400&fit=crop',
            'estoque': 30,
            'bestseller': True,
            'promocao': False,
            'ativo': True
        },
        {
            'titulo': ' 1984',
            'autor': 'George Orwell',
            'categoria': 'Ficção',
            'preco': 38.90,
            'preco_original': 45.00,
            'avaliacao': 4.8,
            'num_avaliadores': 980,
            'descricao': 'Um clássico distópico sobre totalitarismo e controle.',
            'imagem_url': 'https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=300&h=400&fit=crop',
            'estoque': 15,
            'bestseller': True,
            'promocao': True,
            'ativo': True
        },
        {
            'titulo': 'O Alquimista',
            'autor': 'Paulo Coelho',
            'categoria': 'Autoajuda',
            'preco': 35.50,
            'preco_original': None,
            'avaliacao': 4.5,
            'num_avaliadores': 750,
            'descricao': 'A jornada de um pastor em busca de seu tesouro pessoal.',
            'imagem_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=300&h=400&fit=crop',
            'estoque': 20,
            'bestseller': False,
            'promocao': False,
            'ativo': True
        },
        {
            'titulo': 'Sapiens',
            'autor': 'Yuval Noah Harari',
            'categoria': 'História',
            'preco': 55.00,
            'preco_original': 65.00,
            'avaliacao': 4.7,
            'num_avaliadores': 1540,
            'descricao': 'Uma breve história da humanidade.',
            'imagem_url': 'https://images.unsplash.com/photo-1589998059171-988d887df646?w=300&h=400&fit=crop',
            'estoque': 18,
            'bestseller': True,
            'promocao': True,
            'ativo': True
        },
        {
            'titulo': 'Clean Code',
            'autor': 'Robert C. Martin',
            'categoria': 'Tecnologia',
            'preco': 89.90,
            'preco_original': None,
            'avaliacao': 4.9,
            'num_avaliadores': 890,
            'descricao': 'Guia essencial para escrever código limpo e manutenível.',
            'imagem_url': 'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=300&h=400&fit=crop',
            'estoque': 12,
            'bestseller': False,
            'promocao': False,
            'ativo': True
        },
        {
            'titulo': 'Livro Inativo de Teste',
            'autor': 'Autor Desconhecido',
            'categoria': 'Teste',
            'preco': 10.00,
            'preco_original': None,
            'avaliacao': 3.0,
            'num_avaliadores': 5,
            'descricao': 'Este livro está inativo e NÃO deve aparecer no site.',
            'imagem_url': None,
            'estoque': 0,
            'bestseller': False,
            'promocao': False,
            'ativo': False  # INATIVO!
        },
    ]
    
    with app.app_context():
        for livro_data in livros_exemplo:
            livro = Livro(**livro_data)
            db.session.add(livro)
        
        db.session.commit()
        print(f"✅ {len(livros_exemplo)} livros de exemplo adicionados!")

def verificar_consultas():
    """Verifica se as consultas retornam os livros corretos"""
    
    with app.app_context():
        print("\n" + "="*60)
        print("🔍 VERIFICAÇÃO DAS CONSULTAS")
        print("="*60)
        
        # 1. Livros ativos
        livros_ativos = Livro.query.filter_by(ativo=True).all()
        print(f"\n✅ Livros Ativos: {len(livros_ativos)}")
        for livro in livros_ativos:
            print(f"   - {livro.titulo}")
        
        # 2. Livros inativos (não devem aparecer)
        livros_inativos = Livro.query.filter_by(ativo=False).all()
        print(f"\n❌ Livros Inativos (NÃO aparecem no site): {len(livros_inativos)}")
        for livro in livros_inativos:
            print(f"   - {livro.titulo}")
        
        # 3. Bestsellers ativos
        bestsellers = Livro.query.filter_by(bestseller=True, ativo=True).all()
        print(f"\n⭐ Bestsellers Ativos: {len(bestsellers)}")
        for livro in bestsellers:
            print(f"   - {livro.titulo} (Avaliação: {livro.avaliacao})")
        
        # 4. Livros em promoção
        promocoes = Livro.query.filter_by(promocao=True, ativo=True).all()
        print(f"\n🏷️  Livros em Promoção: {len(promocoes)}")
        for livro in promocoes:
            print(f"   - {livro.titulo} (R$ {livro.preco:.2f} de R$ {livro.preco_original:.2f})")
        
        # 5. Novos livros (últimos 6)
        livros_novos = Livro.query.filter_by(ativo=True).order_by(Livro.data_adicao.desc()).limit(6).all()
        print(f"\n🆕 Novos Livros (últimos 6): {len(livros_novos)}")
        for livro in livros_novos:
            print(f"   - {livro.titulo}")
        
        # 6. Bestsellers ordenados por avaliação
        top_bestsellers = Livro.query.filter_by(bestseller=True, ativo=True).order_by(Livro.avaliacao.desc()).limit(4).all()
        print(f"\n🏆 Top Bestsellers (melhores avaliados): {len(top_bestsellers)}")
        for i, livro in enumerate(top_bestsellers, 1):
            print(f"   {i}. {livro.titulo} - {livro.avaliacao}⭐ ({livro.num_avaliadores} avaliações)")
        
        print("\n" + "="*60)

def estatisticas():
    """Mostra estatísticas gerais"""
    
    with app.app_context():
        total = Livro.query.count()
        ativos = Livro.query.filter_by(ativo=True).count()
        inativos = Livro.query.filter_by(ativo=False).count()
        bestsellers = Livro.query.filter_by(bestseller=True, ativo=True).count()
        promocoes = Livro.query.filter_by(promocao=True, ativo=True).count()
        
        print("\n" + "="*60)
        print("📊 ESTATÍSTICAS DO BANCO DE DADOS")
        print("="*60)
        print(f"Total de livros no banco: {total}")
        print(f"  - Ativos (visíveis no site): {ativos}")
        print(f"  - Inativos (ocultos): {inativos}")
        print(f"  - Bestsellers: {bestsellers}")
        print(f"  - Em promoção: {promocoes}")
        print("="*60 + "\n")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🧪 SCRIPT DE TESTE - SISTEMA DE VISIBILIDADE DE LIVROS")
    print("="*60 + "\n")
    
    # Menu
    print("Escolha uma opção:")
    print("1. Adicionar livros de exemplo")
    print("2. Verificar consultas SQL")
    print("3. Mostrar estatísticas")
    print("4. Limpar livros de teste")
    print("5. Fazer tudo (limpar + adicionar + verificar + estatísticas)")
    
    opcao = input("\nOpção (1-5): ").strip()
    
    if opcao == '1':
        adicionar_livros_exemplo()
    elif opcao == '2':
        verificar_consultas()
    elif opcao == '3':
        estatisticas()
    elif opcao == '4':
        limpar_livros_teste()
    elif opcao == '5':
        limpar_livros_teste()
        adicionar_livros_exemplo()
        verificar_consultas()
        estatisticas()
    else:
        print("❌ Opção inválida!")
    
    print("\n✅ Script finalizado!\n")
