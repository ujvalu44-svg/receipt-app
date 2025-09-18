from flask import Flask, jsonify

app = Flask(__name__)
receipts = [["12345", "Inception", "₹150", "₹300"],["67890", "Interstellar", "₹200", "₹350"],["54321", "Tenet", "₹100", "₹250"]]

def get_receipt(uid):
    for receipt in receipts:
        if receipt[0] == uid:
            return receipt
    return [f"Error: No receipt found for UID {uid}"]

@app.route('/')
def home():
    return "Welcome to the Receipt QR App!"

@app.route('/receipt/<uid>')
def receipt(uid):
    data = get_receipt(uid)
    return jsonify(data)

if __name__ == '__main__':
    app.run()
