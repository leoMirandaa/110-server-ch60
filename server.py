from flask import Flask, jsonify, request
from http import HTTPStatus
from flask_cors import CORS

app = Flask(__name__)
# CORS(app)
CORS(app, origins=["http://localhost:5173", "https://miapp.com"])
# CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}})

# http://127.0.0.1:5000/
@app.route("/", methods=["GET"])
def index():
  return "Welcome to Flask framework!"


# http://127.0.0.1:5000/cohort-60
@app.route("/cohort-60", methods=["GET"])
def hello_world():
  print("Cohort 60 endpoint accessed")
  return "Hello Cohort#60" 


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
    "level": "Beginner"  
  }


#? -------- Mini Challenge --------
# - Create a /user endpoint
# - Return a dictionary with:
#             name, role, is_active, and favorite_technologies
# - Test it by visiting http://127.0.0.1:5000/user
@app.route("/user", methods=["GET"])
def get_user():
  user_information = {
    "name": "Leo",
    "role": "FullStack Developer",
    "is_active": True,
    "favorite_technologies": ["Vue.js", "FastAPI"]
  }
  return user_information


student_names = ["Reggie", "Tim", "Zane", "Michael", "Jake", "Jose"]

@app.route("/students", methods=["GET"])
def get_students():
  print("Students endpoint accessed")
  return student_names


@app.route("/students", methods=["POST"])
def add_student():
  student_names.append("Leo")
  return student_names


# -------- Assignment #1 --------
# products = [
#   {"id": 1, "name": "Cake", "price": 25},
#   {"id": 2, "name": "Ice-cream", "price": 5},
#   {"id": 3, "name": "Cookie", "price": 3},
#   {"id": 4, "name": "Chocolate", "price": 10},
#   {"id": 5, "name": "Cookie monster", "price": 33.99},
# ]

products = [
  {"id": 1, "title": "Cake", "price": 25, "category": "Electronics", "image": "https://picsum.photos/seed/1/300/300"},
  {"id": 2, "title": "Ice-cream", "price": 5, "category": "Kitchen", "image": "https://picsum.photos/seed/2/300/300"},
  {"id": 3, "title": "Cookie", "price": 3, "category": "Electronics", "image": "https://picsum.photos/seed/3/300/300"},
  {"id": 4, "title": "Chocolate", "price": 10, "category": "Entertainment", "image": "https://picsum.photos/seed/4/300/300"}
]

# GET /api/products endpoint that returns a list of products
@app.route("/api/products", methods=["GET"])
def get_products():
  return products


# GET /api/products/count returns the number of products in the catalog
@app.route("/api/products/count", methods=["GET"])
def get_product_count():
  count = len(products)
  return count


# -------- Assignment #2 --------
# POST  /api/products 
@app.route("/api/products", methods=["POST"])
def create_product():
  data = request.get_json()
  data["id"] = len(products) + 1
  products.append(data)
  return jsonify({"message": "product added successfully"}), HTTPStatus.CREATED

# GET /api/products/<int:id>
# DELETE api/products/<int:id>

# UPDATE /api/products/2
@app.route("/api/products/<int:id>", methods=["PUT"])
def update_product(id):
  data = request.get_json()
  for product in products:
    if product["id"] == id:
      product["name"] = data.get("name")
      product["price"] = data.get("price")
      return jsonify({"message": "Product updated successfully"}), HTTPStatus.OK
  return jsonify({"message": "Product not found"}), HTTPStatus.NOT_FOUND


# -------- Session #4 --------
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

# -------- Session #2 --------
coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "FALL25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}  
]

# READ all coupons
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
  return jsonify(coupons), HTTPStatus.OK


# CREATE, add a new coupon
@app.route("/api/coupons", methods=["POST"])
def create_coupon():
  new_coupon = request.get_json()
  print(new_coupon)
  coupons.append(new_coupon)
  return jsonify(new_coupon), HTTPStatus.CREATED


# Path parameter
# A path parameter is a dynamic segment of the URL to pinpoint a specific item or resource.
# http://127.0.0.1:5000/greet/leo
@app.route("/greet/<string:name>", methods=["GET"])
def greet(name):
  return f"hello {name}", HTTPStatus.OK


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
      return HTTPStatus.NO_CONTENT # 204
  return jsonify({"message": "Coupon not found"})


if __name__ == "__main__":
  app.run(debug=True)
