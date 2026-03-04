# ==============================
# IMPORTAÇÕES
# ==============================

from flask import Flask, request, jsonify, render_template
from models import db, Usuario, Item, Doacao, Coletado


# ==============================
# CONFIGURAÇÃO APP
# ==============================

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///doacoes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


# ==============================
# ROTAS INTERFACE
# ==============================

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/usuarios_page')
def usuarios_page():
    return render_template('usuarios.html')


@app.route('/itens_page')
def itens_page():
    return render_template('itens.html')


@app.route('/doacoes_page')
def doacoes_page():
    return render_template('doacoes.html')


# ==============================
# USUÁRIOS
# ==============================

@app.route('/usuarios', methods=['POST'])
def criar_usuario():
    try:
        dados = request.json

        if not dados:
            return jsonify({"erro": "Dados não enviados"}), 400

        if not dados.get('tipo'):
            return jsonify({"erro": "Tipo é obrigatório"}), 400

        novo_usuario = Usuario(
            nome=dados.get('nome'),
            email=dados.get('email'),
            telefone=dados.get('telefone'),
            endereco=dados.get('endereco'),
            tipo=dados.get('tipo').lower()
        )

        db.session.add(novo_usuario)
        db.session.commit()

        return jsonify(novo_usuario.to_dict()), 201

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    usuarios = Usuario.query.all()
    return jsonify([u.to_dict() for u in usuarios])


# SOMENTE RECEBEDORES
@app.route('/usuarios/recebedores', methods=['GET'])
def listar_recebedores():
    recebedores = Usuario.query.filter_by(tipo='recebedor').all()
    return jsonify([u.to_dict() for u in recebedores])


# ==============================
# ITENS
# ==============================

@app.route('/itens', methods=['POST'])
def criar_item():
    dados = request.json

    if dados['quantidade'] <= 0:
        return jsonify({"erro": "Quantidade deve ser maior que zero"}), 400

    novo_item = Item(
        nome=dados['nome'],
        descricao=dados['descricao'],
        categoria=dados['categoria'],
        quantidade=dados['quantidade'],
        doador_id=dados['doador_id'],
        status='disponivel'
    )

    db.session.add(novo_item)
    db.session.commit()

    return jsonify(novo_item.to_dict()), 201


@app.route('/itens/disponiveis', methods=['GET'])
def listar_itens_disponiveis():
    itens = Item.query.filter_by(status='disponivel').all()
    return jsonify([item.to_dict() for item in itens])


# ==============================
# DOAÇÕES
# ==============================

@app.route('/doacoes', methods=['POST'])
def criar_doacao():
    dados = request.json

    item = Item.query.get_or_404(dados['item_id'])

    # Verifica se item já foi doado
    if item.status == 'indisponivel':
        return jsonify({"erro": "Item já foi doado"}), 400

    # Verifica se recebedor é realmente recebedor
    recebedor = Usuario.query.get_or_404(dados['recebedor_id'])
    if recebedor.tipo != 'recebedor':
        return jsonify({"erro": "Usuário não é recebedor"}), 400

    # Verifica se doador é realmente doador
    doador = Usuario.query.get_or_404(dados['doador_id'])
    if doador.tipo != 'doador':
        return jsonify({"erro": "Usuário não é doador"}), 400

    # Cria registro da doação
    nova_doacao = Doacao(
        doador_id=dados['doador_id'],
        recebedor_id=dados['recebedor_id'],
        item_id=dados['item_id']
    )

    # Atualiza item
    item.status = 'indisponivel'
    item.recebedor_id = dados['recebedor_id']

    # Registra em COLETADOS
    novo_coletado = Coletado(
        item_id=item.id,
        recebedor_id=dados['recebedor_id']
    )

    db.session.add(nova_doacao)
    db.session.add(novo_coletado)
    db.session.commit()

    return jsonify(nova_doacao.to_dict()), 201


# ==============================
# COLETADOS (DASHBOARD)
# ==============================

@app.route('/coletados', methods=['GET'])
def listar_coletados():

    coletados = (
        db.session.query(Coletado, Item, Usuario)
        .join(Item, Coletado.item_id == Item.id)
        .join(Usuario, Coletado.recebedor_id == Usuario.id)
        .all()
    )

    resultado = []

    for coletado, item, usuario in coletados:
        resultado.append({
            "id": coletado.id,
            "item_nome": item.nome,
            "recebedor_nome": usuario.nome,
            "data_coleta": coletado.data_coleta
        })

    return jsonify(resultado)


# ==============================
# INICIALIZAÇÃO
# ==============================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)