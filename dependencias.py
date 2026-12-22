from sqlalchemy.orm import sessionmaker
from modelos import db

#cria uma sessão com o banco de dados, usada para ler e escrever dados. A sessão é fechada automaticamente após o uso com o yeld
def pegar_sessao():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()
