from flask import Blueprint, request, jsonify
from app.repositories.processo_repository import ProcessoRepository
from app.services.processo_service import ProcessoService

processo_bp = Blueprint('processo_bp', __name__)

# Injeção de dependência manual (simples)
repository = ProcessoRepository()
service = ProcessoService(repository)

@processo_bp.route('/processos', methods=['POST'])
def create_processo():
    data = request.get_json()
    try:
        processo = service.create_processo(data)
        return jsonify(processo.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Erro interno do servidor"}), 500

@processo_bp.route('/processos', methods=['GET'])
def list_processos():
    processos = service.list_processos()
    return jsonify([p.to_dict() for p in processos]), 200

@processo_bp.route('/processos/<int:id>', methods=['GET'])
def get_processo(id):
    processo = service.get_processo(id)
    if processo:
        return jsonify(processo.to_dict()), 200
    return jsonify({"error": "Processo não encontrado"}), 404

@processo_bp.route('/processos/<int:id>/status', methods=['PATCH']) # Ou PUT
def update_status(id):
    data = request.get_json()
    new_status = data.get("status")
    if not new_status:
         return jsonify({"error": "Status é obrigatório"}), 400

    processo = service.update_status(id, new_status)
    if processo:
        return jsonify(processo.to_dict()), 200
    return jsonify({"error": "Processo não encontrado"}), 404

@processo_bp.route('/processos/<int:id>', methods=['DELETE'])
def delete_processo(id):
    success = service.delete_processo(id)
    if success:
        return '', 204
    return jsonify({"error": "Processo não encontrado"}), 404
