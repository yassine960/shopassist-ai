from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Numeric,
    ForeignKey,
    Text,
)
from sqlalchemy.orm import declarative_base, relationship


Base = declarative_base()


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    gender = Column(String(50))
    signup_date = Column(Date)
    country = Column(String(100))

    orders = relationship("Order", back_populates="customer")
    reviews = relationship("ProductReview", back_populates="customer")


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)
    product_name = Column(String(255), nullable=False)
    category = Column(String(100))
    price = Column(Numeric(10, 2))
    stock_quantity = Column(Integer)
    brand = Column(String(100))

    order_items = relationship("OrderItem", back_populates="product")
    reviews = relationship("ProductReview", back_populates="product")


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    order_date = Column(Date)
    total_amount = Column(Numeric(10, 2))
    payment_method = Column(String(50))
    shipping_country = Column(String(100))

    customer = relationship("Customer", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order")


class OrderItem(Base):
    __tablename__ = "order_items"

    order_item_id = Column(Integer, primary_key=True)
    order_id = Column(
        Integer,
        ForeignKey("orders.order_id"),
        nullable=False,
    )
    product_id = Column(
        Integer,
        ForeignKey("products.product_id"),
        nullable=False,
    )
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2))

    order = relationship("Order", back_populates="order_items")
    product = relationship("Product", back_populates="order_items")


class ProductReview(Base):
    __tablename__ = "product_reviews"

    review_id = Column(Integer, primary_key=True)
    product_id = Column(
        Integer,
        ForeignKey("products.product_id"),
        nullable=False,
    )
    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    rating = Column(Integer)
    review_text = Column(Text)
    review_date = Column(Date)

    product = relationship("Product", back_populates="reviews")
    customer = relationship("Customer", back_populates="reviews")