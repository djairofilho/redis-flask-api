from flask import Blueprint, jsonify

products_routes_bp = Blueprint("products_routes", __name__)

@products_routes_bp.route("/products/", methods=["POST"])
def insert_product():
    return jsonify({"message": "Insert product route"}), 201

@products_routes_bp.route("/products/<string:product_name>", methods=["GET"])
def get_product(product_name):
    return jsonify({"message": f"Get product route for {product_name}"}), 200
                        