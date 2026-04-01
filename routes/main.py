from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from extensions import db
from models import Livro, Pedido, ItemPedido, Favorito, Carrinho
from sqlalchemy import func

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def home():
    # Livros em destaque (apenas ativos)
    livros_destaque = Livro.query.filter_by(bestseller=True, ativo=True).limit(3).all()

    # Bestsellers desta semana (apenas ativos)
    bestsellers = Livro.query.filter_by(bestseller=True, ativo=True).order_by(Livro.avaliacao.desc()).limit(4).all()

    # Novos livros adicionados recentemente (apenas ativos)
    livros_novos = Livro.query.filter_by(ativo=True).order_by(Livro.data_adicao.desc()).limit(6).all()

    # Categorias populares (apenas livros ativos)
    categorias = db.session.query(
        Livro.categoria,
        func.count(Livro.id).label('total')
    ).filter(Livro.ativo == True).group_by(Livro.categoria).all()

    # Estatísticas (apenas livros ativos)
    total_livros = Livro.query.filter_by(ativo=True).count()
    total_leitores = db.session.query(func.count(func.distinct(Pedido.user_id))).scalar() or 0

    return render_template('home.html',
                           livros_destaque=livros_destaque,
                           bestsellers=bestsellers,
                           livros_novos=livros_novos,
                           categorias=categorias,
                           total_livros=total_livros,
                           total_leitores=total_leitores)


@main_bp.route('/livros')
def livros():
    categoria = request.args.get('categoria', '')
    busca = request.args.get('busca', '')
    bestseller = request.args.get('bestseller', '')
    promocao = request.args.get('promocao', '')

    # Filtrar apenas livros ativos
    query = Livro.query.filter_by(ativo=True)

    if categoria:
        query = query.filter_by(categoria=categoria)
    
    if bestseller == 'true':
        query = query.filter_by(bestseller=True)

    if promocao == 'true':
        query = query.filter_by(promocao=True)

    if busca:
        query = query.filter(
            (Livro.titulo.contains(busca)) |
            (Livro.autor.contains(busca))
        )

    livros = query.all()
    # Categorias apenas de livros ativos
    categorias = db.session.query(Livro.categoria).filter(Livro.ativo == True).distinct().all()

    return render_template('livros.html',
                           livros=livros,
                           categorias=categorias,
                           categoria_selecionada=categoria,
                           is_bestseller=bestseller == 'true',
                           is_promocao=promocao == 'true')


@main_bp.route('/livro/<int:livro_id>')
def livro_detalhe(livro_id):
    livro = Livro.query.get_or_404(livro_id)
    # Livros relacionados apenas ativos
    livros_relacionados = Livro.query.filter_by(categoria=livro.categoria, ativo=True).filter(Livro.id != livro_id).limit(4).all()

    return render_template('livro_detalhe.html', livro=livro, livros_relacionados=livros_relacionados)


@main_bp.route('/carrinho')
@login_required
def carrinho():
    itens_carrinho = Carrinho.query.filter_by(user_id=current_user.id).all()
    total = sum(item.livro.preco * item.quantidade for item in itens_carrinho)
    return render_template('carrinho.html', itens=itens_carrinho, total=total)


@main_bp.route('/carrinho/adicionar/<int:livro_id>', methods=['POST'])  # ✅ methods corrigido
@login_required
def adicionar_carrinho(livro_id):
    livro = Livro.query.get_or_404(livro_id)

    item_existente = Carrinho.query.filter_by(
        user_id=current_user.id,
        livro_id=livro.id
    ).first()

    if item_existente:
        item_existente.quantidade += 1  # ✅ corrigido
    else:
        novo_item = Carrinho(user_id=current_user.id, livro_id=livro_id)
        db.session.add(novo_item)

    db.session.commit()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'success': True, 'message': 'Livro adicionado ao carrinho!'})

    flash('Livro adicionado ao carrinho!', 'success')
    return redirect(request.referrer or url_for('main.home'))


@main_bp.route('/api/cart')
@login_required
def api_cart():
    itens = Carrinho.query.filter_by(user_id=current_user.id).all()
    total = sum(item.livro.preco * item.quantidade for item in itens)
    
    cart_items = []
    for item in itens:
        cart_items.append({
            'id': item.id,
            'titulo': item.livro.titulo,
            'autor': item.livro.autor,
            'categoria': item.livro.categoria,
            'imagem_url': item.livro.imagem_url,
            'preco': item.livro.preco,
            'quantidade': item.quantidade,
            'subtotal': item.livro.preco * item.quantidade
        })
        
    return jsonify({
        'items': cart_items,
        'total': total,
        'count': len(itens)
    })

@main_bp.route('/api/cart/count')
def api_cart_count():
    if not current_user.is_authenticated:
        return jsonify({'count': 0})
    count = Carrinho.query.filter_by(user_id=current_user.id).count()
    return jsonify({'count': count})


@main_bp.route('/carrinho/remover/<int:item_id>')
@login_required
def remover_carrinho(item_id):
    item = Carrinho.query.get_or_404(item_id)
    if item.user_id == current_user.id:
        db.session.delete(item)
        db.session.commit()
        flash('Item removido do carrinho', 'info')
    return redirect(url_for('main.carrinho'))


@main_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    itens_carrinho = Carrinho.query.filter_by(user_id=current_user.id).all()

    if not itens_carrinho:
        flash('Seu carrinho está vazio', 'danger')
        return redirect(url_for('main.home'))

    total = sum(item.livro.preco * item.quantidade for item in itens_carrinho)

    if request.method == 'POST':
        endereco = request.form.get('endereco')

        novo_pedido = Pedido(
            user_id=current_user.id,
            total=total,
            endereco_entrega=endereco,
            status='Confirmado'
        )
        db.session.add(novo_pedido)
        db.session.flush()

        for item in itens_carrinho:
            item_pedido = ItemPedido(
                pedido_id=novo_pedido.id,
                livro_id=item.livro_id,
                quantidade=item.quantidade,
                preco_unitario=item.livro.preco
            )
            db.session.add(item_pedido)
            db.session.delete(item)

        db.session.commit()
        flash('Pedido realizado com sucesso!', 'success')
        return redirect(url_for('main.dashboard'))
    
    return render_template('checkout.html', itens=itens_carrinho, total=total)


@main_bp.route('/dashboard')
@login_required
def dashboard():
    pedidos = Pedido.query.filter_by(user_id=current_user.id).order_by(Pedido.data_pedido.desc()).all()
    favoritos = Favorito.query.filter_by(user_id=current_user.id).all()  # ✅ filter_by corrigido
    return render_template('dashboard.html', pedidos=pedidos, favoritos=favoritos)  # ✅ corrigido


@main_bp.route('/favoritos/adicionar/<int:livro_id>')  # ✅ @main_bp.route corrigido
@login_required
def adicionar_favoritos(livro_id):  # ✅ parâmetro corrigido
    favorito_existente = Favorito.query.filter_by(  # ✅ filter_by corrigido
        user_id=current_user.id,
        livro_id=livro_id
    ).first()

    if not favorito_existente:
        novo_favorito = Favorito(user_id=current_user.id, livro_id=livro_id)
        db.session.add(novo_favorito)
        db.session.commit()
        flash('Livro adicionado aos favoritos!', 'success')

    return redirect(request.referrer or url_for('main.home'))


@main_bp.route('/favoritos/remover/<int:livro_id>')
@login_required
def remover_favoritos(livro_id):
    favorito = Favorito.query.filter_by(  # ✅ filter_by corrigido
        user_id=current_user.id,
        livro_id=livro_id
    ).first()  # ✅ () adicionado

    if favorito:
        db.session.delete(favorito)
        db.session.commit()
        flash('Livro removido dos Favoritos.', 'info')

    return redirect(request.referrer or url_for('main.dashboard'))


@main_bp.route('/user_profile')
@login_required
def user_profile():
    return render_template('user_profile.html', user=current_user)