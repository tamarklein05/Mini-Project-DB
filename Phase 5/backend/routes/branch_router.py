from flask import Blueprint, request, jsonify
from services.branch_service import (
    get_all_branches,
    get_total_branches,
    add_branch,
    update_branch,
    delete_branch,
    get_branch_by_id
)

branch_router = Blueprint("branch_router", __name__)


# -----------------------------
# GET ALL
# -----------------------------
@branch_router.route("/branches", methods=["GET"])
def get_branches():
    data = get_all_branches()
    total = get_total_branches()

    return jsonify({
        "total": total,
        "data": data
    })


# -----------------------------
# GET BY ID
# -----------------------------
@branch_router.route("/branches/<int:branch_id>", methods=["GET"])
def get_branch(branch_id):
    branch = get_branch_by_id(branch_id)

    if not branch:
        return jsonify({"error": "Branch not found"}), 404

    return jsonify(branch)


# -----------------------------
# ADD
# -----------------------------
@branch_router.route("/branches", methods=["POST"])
def create_branch():
    try:
        data = request.json
        add_branch(data)
        return jsonify({"message": "Branch created successfully"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# -----------------------------
# UPDATE
# -----------------------------
@branch_router.route("/branches/<int:branch_id>", methods=["PUT"])
def edit_branch(branch_id):
    try:
        data = request.json
        update_branch(branch_id, data)
        return jsonify({"message": "Branch updated successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# -----------------------------
# DELETE
# -----------------------------
@branch_router.route("/branches/<int:branch_id>", methods=["DELETE"])
def remove_branch(branch_id):
    try:
        delete_branch(branch_id)
        return jsonify({"message": "Branch deleted successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400