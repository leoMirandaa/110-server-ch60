# ? ---------------- 👨‍🏫 Session #1 ----------------
from flask import Flask, jsonify, request
from http import HTTPStatus
from flask_cors import CORS
from responses import bad_request, created_response

app = Flask(__name__)
# CORS(app)
CORS(app, origins=["http://localhost:5173", "http://localhost:5174", "https://miapp.com"])
# CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}})


# http://127.0.0.1:5000/
@app.route("/", methods=["GET"])
def index():
    return "Welcome to Flask framework!"


# http://127.0.0.1:5000/cohort-60
@app.route("/cohort-60", methods=["GET"])
def hello_world():
    print("Cohort 60 endpoint accessed")
    return "John, Pam, Dwight, Michael, Oscar"


# http://127.0.0.1:5000/cohort-61
@app.route("/cohort-61", methods=["GET"])
def hello_world2():
    print("Cohort 60 endpoint accessed")
    return "Eric, Mat, Jeuan, Micah, Brant"


# http://127.0.0.1:5000/contact
@app.route("/contact", methods=["GET"])
def contact():
    information = {"email": "lmiranda@sdgku.edu", "phone": "619-123-4567"}
    return information


@app.route("/course", methods=["GET"])
def course_information():
    return {
        "title": "Introductory Web API Flask",
        "duration": "4 sessions",
        "level": "Beginner",
    }


# todo -------- Mini Challenge --------
# - Create a /user endpoint
# - Return a dictionary with: name, role, is_active, and favorite_technologies
# - Test it by visiting http://127.0.0.1:5000/user
@app.route("/user", methods=["GET"])
def get_user():
    user_information = {
        "name": "Leo",
        "role": "FullStack Developer",
        "is_active": True,
        "favorite_technologies": ["Vue.js", "FastAPI"],
    }
    return user_information


student_names = ["Reggie", "Tim", "Zane", "Michael", "Jake", "Jose"]


@app.route("/students", methods=["GET"])
def get_students():
    print("Students endpoint accessed")
    return student_names


# ? ---------------- 👨‍🏫 Session #2 ----------------

# Path parameter
# Is a dynamic part of a URL used to identify a specific item or resource within an API.
# http://127.0.0.1:5000/greet/leo
@app.route("/greet/<string:name>", methods=["GET"])
def greet(name):
    return f"hello {name}", HTTPStatus.OK


@app.route("/students", methods=["POST"])
def add_student():
    student_names.append("Leo")
    return student_names


products = [
    {
        "_id": 1,
        "title": "Nintendo Switch",
        "price": 299,
        "category": "entertainment",
        "image": "https://picsum.photos/seed/1/300/300",
    },
    {
        "_id": 2,
        "title": "Smart Refrigerator",
        "price": 899,
        "category": "kitchen",
        "image": "https://picsum.photos/seed/2/300/300",
    },
    {
        "_id": 3,
        "title": "Bluetooth Speaker",
        "price": 79,
        "category": "electronics",
        "image": "https://picsum.photos/seed/3/300/300",
    },
    {
        "_id": 4,
        "title": "Air Fryer",
        "price": 129,
        "category": "kitchen",
        "image": "https://picsum.photos/seed/4/300/300",
    },
    {
        "_id": 5,
        "title": "Wireless Mouse",
        "price": 39,
        "category": "electronics",
        "image": "https://picsum.photos/seed/5/300/300",
    },
]


# GET /api/products endpoint that returns a list of products
@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify({
        "success": True,
        "message": "Products retrieved successfully",
        "data": products,
    })


# POST  /api/products
@app.route("/api/products", methods=["POST"])
def create_product():
    print(request.get_json())
    new_product = request.get_json()

    # Validate required fields
    required_fields = ["title", "price", "category", "image"]
    missing_fields = [field for field in required_fields if field not in new_product]
    if missing_fields:
      return bad_request(f"Missing fields: {', '.join(missing_fields)}")

    # Validate categories
    allowed_categories = ["kitchen", "electronics", "entertainment"]
    if (new_product["category"]).lower() not in allowed_categories:
        return bad_request("Invalid category")
    
    new_product["_id"] = len(products) + 1
    products.append(new_product)
    return created_response("Product created successfully", new_product)


    # Validate required fields
    # allowed_categories = ["kitchen", "electronics", "entertainment"]
    # if new_product.get("category") not in allowed_categories:
    #     return jsonify({
    #         "success": False,
    #         "message": "Invalid Category"
    #     }), HTTPStatus.BAD_REQUEST
    
    # new_product["_id"] = len(products) + 1
    # products.append(new_product)
    # return jsonify({
    #     "success": True,
    #     "message": "Product created successfully",
    #     "data": new_product,
    # }),HTTPStatus.CREATED,
    # return jsonify({"message": "product added successfully"}), HTTPStatus.CREATED


# GET /api/products/<int:id>
@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product_by_id(product_id):
    for product in products:
        if product["_id"] == product_id:
            return jsonify({
                "success": True,
                "message": "Product retrieved successfully",
                "data": product,
            }),HTTPStatus.OK,

    return jsonify({
        "success": False, 
        "message": "Product not found"
    }), HTTPStatus.NOT_FOUND,


# DELETE /api/products/<int:id> - delete product by ID
@app.route("/api/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    for index, product in enumerate(products):
        if product["_id"] == id:
            deleted_product = products.pop(index)
            # return jsonify({"message": "Product deleted", "product": deleted}), 200
            return jsonify({
                "success": True,
                "message": "Product deleted successfully",
                "data": deleted_product
            }),HTTPStatus.OK

    return jsonify({
        "success": False, 
        "error": "Product not found"
    }), HTTPStatus.NOT_FOUND


# ? ---------------- 👨‍🏫 Session #3 ----------------


# UPDATE /api/products/2
@app.route("/api/products/<int:id>", methods=["PUT"])
def update_product(id):
    data = request.get_json()
    for product in products:
        if product["_id"] == id:
            product["title"] = data.get("title", product["title"])
            product["price"] = data.get("price", product["price"])
            product["category"] = data.get("category", product["category"])
            product["image"] = data.get("image", product["image"])
            return jsonify({
                "success": True,
                "message": "Product updated successfully",
                "data": product,
            }),HTTPStatus.OK,

    return jsonify({
        "success": False, 
        "message": "Product not found"
    }),HTTPStatus.NOT_FOUND,
    

# Query parameters
# A query parameter is added to the end of the URL to filter, sort or modify the response.
# GET /api/products/search?name=xxxx
@app.route("/api/products/search", methods=["GET"])
def get_product_by_name():
    keyword = request.args.get("name").lower()

    matched = []
    for product in products:
        if keyword in product["name"].lower():
            matched.append(product)
        # if product["name"].lower() == keyword:

    return jsonify({"results": matched}), HTTPStatus.OK


# todo -------- 📄 ASSIGNMENT #1 --------
coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10},
    {"_id": 2, "code": "FALL25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50},
]


# READ all coupons
# @app.route("/api/coupons", methods=["GET"])
# def get_coupons():
#   return jsonify(coupons), HTTPStatus.OK
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return jsonify({
        "success": True,
        "message": "Coupons retrieved successfully",
        "data": coupons,
    }),HTTPStatus.OK


@app.route("/api/coupons/count", methods=["GET"])
def get_coupon_count():
    count = len(coupons)
    return count


# todo -------- 📄 ASSIGNMENT #2 --------

# CREATE, add a new coupon
@app.route("/api/coupons", methods=["POST"])
def create_coupon():
    new_coupon = request.get_json()
    print(new_coupon)
    coupons.append(new_coupon)
    return jsonify(new_coupon), HTTPStatus.CREATED


# GET - get a coupon by id
@app.route("/api/coupons/<int:id>", methods=["GET"])
def get_coupon_by_id(id):
    for coupon in coupons:
        if coupon["_id"] == id:
            return jsonify(coupon), HTTPStatus.OK
    return jsonify({"message": "Coupon not found"}), HTTPStatus.NOT_FOUND


# UPDATE -


# DELETE - delete a coupon
@app.route("/api/coupons/<int:id>", methods=["DELETE"])
def delete_coupon(id):
    for index, coupon in enumerate(coupons):
        if coupon["_id"] == id:
            coupons.pop(index)
            return HTTPStatus.NO_CONTENT  # 204
    return jsonify({"message": "Coupon not found"})


# todo -------- 📄 FINAL REPORT --------
# PUT /api/coupons/<int:id> - edit a coupon by ID
@app.route("/api/coupons/<int:id>", methods=["PUT"])
def update_coupon(id):
    data = request.get_json()
    for coupon in coupons:
        if coupon["_id"] == id:
            coupon.update(
                {
                    "code": data.get("code", coupon["code"]),
                    "discount": data.get("discount", coupon["discount"]),
                }
            )
            return jsonify(coupon), 200
    return jsonify({"error": "Coupon not found"}), 404


# GET /api/coupons/search?max_discount=30
@app.route("/api/coupons/search", methods=["GET"])
def search_coupons():
    try:
        max_discount = int(request.args.get("max_discount", 30))
    except ValueError:
        return jsonify({"error": "Invalid discount value"}), 400

    filtered = [c for c in coupons if c["discount"] < max_discount]
    return jsonify(filtered), 200


if __name__ == "__main__":
    app.run(debug=True)
