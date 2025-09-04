from flask import Blueprint, jsonify, request

from src.main.composer.pessoa_juridica_composer import pessoa_juridica_composer

pessoa_juridica_route_bp = Blueprint("pessoa_juridica_routes", __name__)

view = pessoa_juridica_composer() 


@pessoa_juridica_route_bp.route("/pessoa-juridica/criar", methods=["POST"])
def criar():    
    response_person = view.cadastrar_pessoa_juridica(request.json)
    return jsonify({ "Pessoa": response_person }), 201


@pessoa_juridica_route_bp.route("/pessoa-juridica/listar", methods=["GET"])
def listar():    
    lista_pessoas = view.listar_pessoas()
    return jsonify({ "Pessoas": lista_pessoas }), 200


@pessoa_juridica_route_bp.route("/pessoa-juridica/saldo", methods=["POST"])
def consultar_saldo():    
    message = view.consultar_saldo(request.json)
    return jsonify({ "message": message }), 200


@pessoa_juridica_route_bp.route("/pessoa-juridica/sacar", methods=["POST"])
def sacar_dinheiro():    
    message = view.sacar_dinheiro(request.json)
    return jsonify({ "message": message }), 200


@pessoa_juridica_route_bp.route("/pessoa-juridica/depositar", methods=["POST"])
def depositar_dinheiro():    
    message = view.depositar_dinheiro(request.json)
    return jsonify({ "message": message }), 200


@pessoa_juridica_route_bp.route("/pessoa-juridica/extrato", methods=["POST"])
def extrato():    
    result_extrato = view.realizar_extrato(request.json)     
    return jsonify({ "Extrato": result_extrato }), 200