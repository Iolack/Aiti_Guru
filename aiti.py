from flask import Flask, request, jsonify
from models import datab, Product, OrderItem
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://postgres:1234@localhost:5432/Aiti_Guru')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

datab.init_app(app)

@app.route('/add_to_order', methods=['POST'])
def add_to_order():
    data = request.get_json()
    if not all(key in data for key in ('order_id', 'product_id', 'quantity')):
        return jsonify({'message': 'Invalid input'}), 400

    try:
        product = Product.query.get(data['product_id'])
        if not product or product.quantity < data['quantity']:
            return jsonify({'message': 'Product is out of stock'}), 400

        existing_item = OrderItem.query.filter_by(order_id=data['order_id'], product_id=data['product_id']).first()
        if existing_item:
            existing_item.quantity += data['quantity']
        else:
            new_item = OrderItem(
                order_id=data['order_id'],
                product_id=data['product_id'],
                quantity=data['quantity']
            )
            datab.session.add(new_item)

        product.quantity -= data['quantity']

        datab.session.commit()
        return jsonify({'message': 'Item added to order successfully'})
    except Exception as e:
        datab.session.rollback()
        return jsonify({'message': str(e)}), 500

if __name__ == '__main__':
    with app.app_context():
        datab.create_all()
    app.run(debug=True)