from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


# ==============================
# CLASSE USUARIO
# ==============================
class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    endereco = db.Column(db.String(200), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)

    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)

    # 🔥 RELACIONAMENTOS CORRETOS
    itens_doados = db.relationship(
        'Item',
        foreign_keys='Item.doador_id',
        backref='doador',
        lazy=True
    )

    itens_recebidos = db.relationship(
        'Item',
        foreign_keys='Item.recebedor_id',
        backref='recebedor',
        lazy=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "endereco": self.endereco,
            "tipo": self.tipo,
            "data_cadastro": self.data_cadastro
        }


# ==============================
# CLASSE ITEM
# ==============================
class Item(db.Model):
    __tablename__ = 'itens'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default='disponivel')

    data_publicacao = db.Column(db.DateTime, default=datetime.utcnow)

    doador_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    recebedor_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "categoria": self.categoria,
            "quantidade": self.quantidade,
            "status": self.status,
            "data_publicacao": self.data_publicacao,
            "doador_id": self.doador_id,
            "recebedor_id": self.recebedor_id
        }


# ==============================
# CLASSE DOACAO
# ==============================
class Doacao(db.Model):
    __tablename__ = 'doacoes'

    id = db.Column(db.Integer, primary_key=True)

    doador_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    recebedor_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    item_id = db.Column(db.Integer, db.ForeignKey('itens.id'), nullable=False)

    data = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "doador_id": self.doador_id,
            "recebedor_id": self.recebedor_id,
            "item_id": self.item_id,
            "data": self.data
        }


# ==============================
# CLASSE COLETADO
# ==============================
class Coletado(db.Model):
    __tablename__ = 'coletados'

    id = db.Column(db.Integer, primary_key=True)

    item_id = db.Column(db.Integer, db.ForeignKey('itens.id'), nullable=False)
    recebedor_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    data_coleta = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "item_id": self.item_id,
            "recebedor_id": self.recebedor_id,
            "data_coleta": self.data_coleta
        }