#   Core:   conecta API Flask + Database SQL + View Model

from flask import Flask, jsonify, request
import config_db

#   Pegar nome da DataBase e setar FLask
app = Flask(__name__)

#   Construir Conexoes HTTP

#   Conectar DataBase à API e vice-versa

#   Retornar outputs com uso da View Model

if __name__ == "__main__":
    #   Setar configs do BD
    config_db.iniciar()

    #   Rodar API 
    app.run()