# responses.py
from flask import jsonify
from http import HTTPStatus

def success_response(message, data=None):
    return jsonify({
        "success": True,
        "message": message,
        "data": data
    }), HTTPStatus.OK # 200


def created_response(message, data=None):
    return jsonify({
        "success": True,
        "message": message,
        "data": data
    }), HTTPStatus.CREATED # 201


# Invalid o incomplete data
def bad_request(message="Bad request"):
    return jsonify({
        "success": False,
        "message": message
    }), HTTPStatus.BAD_REQUEST # 400


# Client tried to access a resource without valid credentials. missing or invalid tokens, API keys, or login info.
def unauthorized(message="Unauthorized"):
    return jsonify({
        "success": False,
        "message": message
    }), HTTPStatus.UNAUTHORIZED # 401


# Client sent valid data, but the resource already exists or violates a rule
def conflict(message="Conflict"):
    return jsonify({
        "success": False,
        "message": message
    }), HTTPStatus.CONFLICT # 409


def not_found(message="Resource not found"):
    return jsonify({
        "success": False,
        "message": message
    }), HTTPStatus.NOT_FOUND # 404


def internal_error(message="Internal server error"):
    return jsonify({
        "success": False,
        "message": message
    }), HTTPStatus.INTERNAL_SERVER_ERROR # 500