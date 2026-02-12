from sqlalchemy import create_engine
base = declarative_base()
engine = create_engine('sqlite:///amazon.db')
class product(base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)
    description = Column(String)
    category = Column(String)
    image = Column(String)
    stock = Column(Integer)
    size = Column(String)
    color = Column(String)
    brand = Column(String)
    isprime = Column(Boolean)
    taxpercentage = Column(Integer)
    
class user(base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)
    address = Column(String)
    phone = Column(Integer)
    alt_phone = Column(Integer)
    isprime = Column(Boolean)
    
class Order(base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    price = Column(Integer)
    total = Column(Integer)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    payment_type = Column(String)
    payment_status = Column(String)
    
    class cart(base):
        __tablename__ = 'carts'
        id = Column(Integer, primary_key=True)
        user_id = Column(Integer, ForeignKey('users.id'))
        product_id = Column(Integer, ForeignKey('products.id'))
        quantity = Column(Integer)
        price = Column(Integer)
        total = Column(Integer)
        created_at = Column(DateTime, default=datetime.now)
        updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    class wishlist(base):
        __tablename__ = 'wishlists'
        id = Column(Integer, primary_key=True)
        user_id = Column(Integer, ForeignKey('users.id'))
        product_id = Column(Integer, ForeignKey('products.id'))
        created_at = Column(DateTime, default=datetime.now)
        updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    class product_review(base):
        __tablename__ = 'product_reviews'
        id = Column(Integer, primary_key=True)
        product_id = Column(Integer, ForeignKey('products.id'))
        user_id = Column(Integer, ForeignKey('users.id'))
        rating = Column(Integer)
        review = Column(String)
        created_at = Column(DateTime, default=datetime.now)
        updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    class order_details(base):
        __tablename__ = 'order_details'
        id = Column(Integer, primary_key=True)
        order_id = Column(Integer, ForeignKey('orders.id'))
        product_id = Column(Integer, ForeignKey('products.id'))
        quantity = Column(Integer)
        price = Column(Integer)
        total = Column(Integer)
        created_at = Column(DateTime, default=datetime.now)
        updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
