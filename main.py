from fastapi import FastAPI, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from dependencias import pegar_sessao
from modelos import Rede, No, Ligacao
from rotas import rotas

app = FastAPI()
templates = Jinja2Templates(directory="templates")

#rotas de API / Lógica
app.include_router(rotas)

#rotas que devolve página HTML, buscam dados no banco e renderizam as páginas visuais
#o request é o empacotamento das informações que o navegador envia para o servidor. É usado pelo Jinja2Templates para renderizar a página HTML
@app.get("/app")
def listar_redes_pagina(request: Request, session: Session = Depends(pegar_sessao)):
    redes_salvas = session.query(Rede).all()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"redes": redes_salvas}
    )


@app.get("/editor/{rede_id}")
def abrir_editor(request: Request, rede_id: int, session: Session = Depends(pegar_sessao)):
    rede = session.query(Rede).filter(Rede.id == rede_id).first()
    nos = session.query(No).filter(No.rede_id == rede_id).all()

    ids_nos = [no.id for no in nos]
    ligacoes = [
        lig for lig in session.query(Ligacao).all()
        if lig.no_origem_id in ids_nos and lig.no_destino_id in ids_nos
    ]

    return templates.TemplateResponse(
        request=request,
        name="cri_rede.html",
        context={"rede": rede, "nos": nos, "ligacoes": ligacoes}
    )
