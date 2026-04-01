from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from functools import wraps
from extensions import db
from models import Livro, Pedido, ItemPedido, User
from sqlalchemy import func, desc
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

# Decorator para verificar se o usuário é admin
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Por favor, faça login para acessar esta página.', 'warning')
            return redirect(url_for('auth.login'))
        if not current_user.is_admin:
            flash('Você não tem permissão para acessar esta página.', 'danger')
            return redirect(url_for('main.home'))
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    """Dashboard principal com visão geral e estatísticas"""
    
    # Estatísticas gerais
    total_pedidos = Pedido.query.count()
    receita_total = db.session.query(func.sum(Pedido.total)).scalar() or 0
    pedidos_pendentes = Pedido.query.filter_by(status='Pendente').count()
    
    # Ticket médio
    ticket_medio = receita_total / total_pedidos if total_pedidos > 0 else 0
    
    # Total de produtos vendidos
    produtos_vendidos = db.session.query(func.sum(ItemPedido.quantidade)).scalar() or 0
    
    # Taxa de conversão (simulada - seria pedidos/visitas)
    taxa_conversao = 0  # Pode implementar tracking de visitas depois
    
    # Taxa de entrega (pedidos entregues / total)
    pedidos_entregues = Pedido.query.filter_by(status='Entregue').count()
    taxa_entrega = (pedidos_entregues / total_pedidos * 100) if total_pedidos > 0 else 0
    
    # Top 5 livros mais vendidos por quantidade
    top_livros_quantidade = db.session.query(
        Livro.titulo,
        Livro.autor,
        Livro.imagem_url,
        func.sum(ItemPedido.quantidade).label('total_quantidade'),
        func.sum(ItemPedido.quantidade * ItemPedido.preco_unitario).label('receita')
    ).join(ItemPedido).group_by(Livro.id).order_by(desc('total_quantidade')).limit(5).all()
    
    # Top 5 livros por receita
    top_livros_receita = db.session.query(
        Livro.titulo,
        Livro.autor,
        Livro.imagem_url,
        func.sum(ItemPedido.quantidade).label('total_quantidade'),
        func.sum(ItemPedido.quantidade * ItemPedido.preco_unitario).label('receita')
    ).join(ItemPedido).group_by(Livro.id).order_by(desc('receita')).limit(5).all()
    
    # Pedidos recentes
    pedidos_recentes = Pedido.query.order_by(Pedido.data_pedido.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_pedidos=total_pedidos,
                         receita_total=receita_total,
                         ticket_medio=ticket_medio,
                         pedidos_pendentes=pedidos_pendentes,
                         produtos_vendidos=produtos_vendidos,
                         taxa_conversao=taxa_conversao,
                         taxa_entrega=taxa_entrega,
                         top_livros_quantidade=top_livros_quantidade,
                         top_livros_receita=top_livros_receita,
                         pedidos_recentes=pedidos_recentes)


@admin_bp.route('/pedidos')
@login_required
@admin_required
def pedidos():
    """Página de gerenciamento de pedidos"""
    
    # Filtros
    status_filter = request.args.get('status', '')
    data_inicio = request.args.get('data_inicio', '')
    data_fim = request.args.get('data_fim', '')
    busca = request.args.get('busca', '')
    
    query = Pedido.query
    
    # Aplicar filtros
    if status_filter:
        query = query.filter_by(status=status_filter)
    
    if data_inicio:
        data_inicio_obj = datetime.strptime(data_inicio, '%Y-%m-%d')
        query = query.filter(Pedido.data_pedido >= data_inicio_obj)
    
    if data_fim:
        data_fim_obj = datetime.strptime(data_fim, '%Y-%m-%d')
        query = query.filter(Pedido.data_pedido <= data_fim_obj)
    
    if busca:
        query = query.filter(
            (Pedido.id == int(busca) if busca.isdigit() else False) |
            (Pedido.usuario.has(User.nome.contains(busca)))
        )
    
    pedidos_list = query.order_by(Pedido.data_pedido.desc()).all()
    
    return render_template('admin/pedidos.html', 
                         pedidos=pedidos_list,
                         status_filter=status_filter)


@admin_bp.route('/pedido/<int:pedido_id>')
@login_required
@admin_required
def pedido_detalhes(pedido_id):
    """Retorna detalhes de um pedido específico em JSON"""
    pedido = Pedido.query.get_or_404(pedido_id)
    
    return jsonify({
        'id': pedido.id,
        'cliente': pedido.usuario.nome,
        'email': pedido.usuario.email,
        'data': pedido.data_pedido.strftime('%d/%m/%Y %H:%M'),
        'status': pedido.status,
        'total': pedido.total,
        'endereco': pedido.endereco_entrega,
        'itens': [{
            'livro': item.livro.titulo,
            'autor': item.livro.autor,
            'quantidade': item.quantidade,
            'preco_unitario': item.preco_unitario,
            'subtotal': item.quantidade * item.preco_unitario,
            'imagem': item.livro.imagem_url
        } for item in pedido.itens]
    })


@admin_bp.route('/pedido/<int:pedido_id>/status', methods=['POST'])
@login_required
@admin_required
def atualizar_status_pedido(pedido_id):
    """Atualiza o status de um pedido"""
    pedido = Pedido.query.get_or_404(pedido_id)
    novo_status = request.form.get('status')
    
    if novo_status in ['Pendente', 'Confirmado', 'Enviado', 'Entregue', 'Cancelado']:
        pedido.status = novo_status
        db.session.commit()
        flash(f'Status do pedido #{pedido_id} atualizado para {novo_status}', 'success')
    else:
        flash('Status inválido', 'danger')
    
    return redirect(url_for('admin.pedidos'))


@admin_bp.route('/produtos')
@login_required
@admin_required
def produtos():
    """Página de gerenciamento de produtos"""
    
    categoria_filter = request.args.get('categoria', '')
    busca = request.args.get('busca', '')
    
    query = Livro.query
    
    if categoria_filter:
        query = query.filter_by(categoria=categoria_filter)
    
    if busca:
        query = query.filter(
            (Livro.titulo.contains(busca)) |
            (Livro.autor.contains(busca))
        )
    
    livros = query.order_by(Livro.data_adicao.desc()).all()
    categorias = db.session.query(Livro.categoria).distinct().all()
    
    return render_template('admin/produtos.html', 
                         livros=livros,
                         categorias=categorias,
                         categoria_filter=categoria_filter)


@admin_bp.route('/produto/<int:livro_id>')
@login_required
@admin_required
def produto_detalhes(livro_id):
    """Retorna detalhes de um produto em JSON"""
    livro = Livro.query.get_or_404(livro_id)
    
    return jsonify({
        'id': livro.id,
        'titulo': livro.titulo,
        'autor': livro.autor,
        'categoria': livro.categoria,
        'preco': livro.preco,
        'preco_original': livro.preco_original,
        'estoque': livro.estoque,
        'descricao': livro.descricao,
        'imagem_url': livro.imagem_url,
        'avaliacao': livro.avaliacao,
        'bestseller': livro.bestseller,
        'promocao': livro.promocao,
        'ativo': livro.ativo
    })


@admin_bp.route('/produto/novo', methods=['POST'])
@login_required
@admin_required
def adicionar_produto():
    """Adiciona um novo produto"""
    
    novo_livro = Livro(
        titulo=request.form.get('titulo'),
        autor=request.form.get('autor'),
        categoria=request.form.get('categoria'),
        preco=float(request.form.get('preco')),
        preco_original=float(request.form.get('preco_original')) if request.form.get('preco_original') else None,
        estoque=int(request.form.get('estoque', 0)),
        descricao=request.form.get('descricao'),
        imagem_url=request.form.get('imagem_url'),
        avaliacao=float(request.form.get('avaliacao', 0)),
        bestseller='bestseller' in request.form,
        promocao='promocao' in request.form,
        ativo='ativo' in request.form
    )
    
    db.session.add(novo_livro)
    db.session.commit()
    
    flash(f'Livro "{novo_livro.titulo}" adicionado com sucesso!', 'success')
    return redirect(url_for('admin.produtos'))


@admin_bp.route('/produto/<int:livro_id>/editar', methods=['POST'])
@login_required
@admin_required
def editar_produto(livro_id):
    """Edita um produto existente"""
    
    livro = Livro.query.get_or_404(livro_id)
    
    livro.titulo = request.form.get('titulo')
    livro.autor = request.form.get('autor')
    livro.categoria = request.form.get('categoria')
    livro.preco = float(request.form.get('preco'))
    livro.preco_original = float(request.form.get('preco_original')) if request.form.get('preco_original') else None
    livro.estoque = int(request.form.get('estoque'))
    livro.descricao = request.form.get('descricao')
    livro.imagem_url = request.form.get('imagem_url')
    livro.avaliacao = float(request.form.get('avaliacao', 0))
    livro.bestseller = 'bestseller' in request.form
    livro.promocao = 'promocao' in request.form
    livro.ativo = 'ativo' in request.form
    
    db.session.commit()
    
    flash(f'Livro "{livro.titulo}" atualizado com sucesso!', 'success')
    return redirect(url_for('admin.produtos'))


@admin_bp.route('/produto/<int:livro_id>/deletar', methods=['POST'])
@login_required
@admin_required
def deletar_produto(livro_id):
    """Deleta um produto"""
    
    livro = Livro.query.get_or_404(livro_id)
    titulo = livro.titulo
    
    db.session.delete(livro)
    db.session.commit()
    
    flash(f'Livro "{titulo}" deletado com sucesso!', 'success')
    return redirect(url_for('admin.produtos'))


@admin_bp.route('/produto/<int:livro_id>/toggle-ativo', methods=['POST'])
@login_required
@admin_required
def toggle_ativo_produto(livro_id):
    """Ativa ou desativa um produto"""
    
    livro = Livro.query.get_or_404(livro_id)
    livro.ativo = not livro.ativo
    
    db.session.commit()
    
    status = "ativado" if livro.ativo else "desativado"
    flash(f'Livro "{livro.titulo}" {status} com sucesso!', 'success')
    
    return redirect(url_for('admin.produtos'))
