from flask import Flask, jsonify, request

app = Flask(__name__)

# Dummy inventory
inventory = [
    {"id": 1, "item": "Laptop", "quantity": 5},
    {"id": 2, "item": "Mouse", "quantity": 10}
]

@app.route('/')
def home():
    return "Welcome to the Inventory App!"

@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory)

@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.get_json()
    inventory.append({
        "id": len(inventory) + 1,
        "item": data.get("item"),
        "quantity": data.get("quantity", 0)
    })
    return jsonify({"message": "Item added!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) 