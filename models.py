from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import relationship
from flask_sqlalchemy import SQLAlchemy

datab = SQLAlchemy()

class Client(datab.Model):
    __tablename__ = 'clients'
    client_id = Column(Integer, primary_key=True)
    name = Column(String(255))
    orders = relationship("Order", backref="client")

class Order(datab.Model):
    __tablename__ = 'orders'
    order_id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey('clients.client_id'))
    created_at = Column(DateTime, default=datetime.now)
    items = relationship("OrderItem", backref="order")

class Product(datab.Model):
    __tablename__ = 'products'
    product_id = Column(Integer, primary_key=True)
    name = Column(String(255))
    quantity = Column(Integer, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)

class OrderItem(datab.Model):
    __tablename__ = 'orderitems'
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.order_id'))
    product_id = Column(Integer, ForeignKey('products.product_id'))
    quantity = Column(Integer, nullable=False)
    product = relationship("Product")