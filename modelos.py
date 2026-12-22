from sqlalchemy import create_engine, Column, ForeignKey, String, Integer
from sqlalchemy.orm import declarative_base

#abre o motor de conexão com o banco de dados SQLite e cria a base de dados se não existir
db = create_engine(f'sqlite:///banco.db')
#cria a classe mãe do SQLAlchemy, toda a classe que herda Base, é mapeada em uma tabela do banco de dados
Base = declarative_base()

class Rede(Base):
    __tablename__ = 'redes'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String)


class No(Base):
    __tablename__ = 'nos'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String)
    rede_id = Column(Integer, ForeignKey('redes.id'))
    camada = Column(String)
    descricao = Column(String, default="")
    status = Column(String, default="")
    metrica = Column(String, default="")
    dono = Column(String, default="")
    prazo = Column(String, default="")


class Ligacao(Base):
    __tablename__ = 'ligacoes'

    id = Column(Integer, primary_key=True, autoincrement=True)
    no_origem_id = Column(Integer, ForeignKey('nos.id'))
    no_destino_id = Column(Integer, ForeignKey('nos.id'))

#roda na inicializacao e verifica se o banco e as tabelas existem, se nao existirem, cria
Base.metadata.create_all(db)
