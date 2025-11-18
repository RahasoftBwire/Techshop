from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from config import Config
from models import db, User, Product, Order, OrderItem
from openai import OpenAI
from datetime import timedelta
from chatbot_ai import triventa_chatbot

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)
db.init_app(app)
jwt = JWTManager(app)

# OpenAI client (optional fallback)
openai_client = OpenAI(api_key=app.config['OPENAI_API_KEY']) if app.config['OPENAI_API_KEY'] else None

# Authentication routes
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if User.query.filter_by(email=data.get('email')).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    if User.query.filter_by(username=data.get('username')).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    user = User(
        email=data.get('email'),
        username=data.get('username'),
        full_name=data.get('full_name', '')
    )
    user.set_password(data.get('password'))
    
    db.session.add(user)
    db.session.commit()
    
    access_token = create_access_token(
        identity=user.id,
        expires_delta=timedelta(days=7)
    )
    
    return jsonify({
        'message': 'User registered successfully',
        'user': user.to_dict(),
        'access_token': access_token
    }), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    
    user = User.query.filter_by(email=data.get('email')).first()
    
    if not user or not user.check_password(data.get('password')):
        return jsonify({'error': 'Invalid email or password'}), 401
    
    access_token = create_access_token(
        identity=user.id,
        expires_delta=timedelta(days=7)
    )
    
    return jsonify({
        'message': 'Login successful',
        'user': user.to_dict(),
        'access_token': access_token
    }), 200

@app.route('/api/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify(user.to_dict()), 200

# Product routes
@app.route('/api/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    search = request.args.get('search')
    
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    
    if search:
        query = query.filter(Product.name.contains(search) | Product.description.contains(search))
    
    products = query.all()
    return jsonify([product.to_dict() for product in products]), 200

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict()), 200

@app.route('/api/products/categories', methods=['GET'])
def get_categories():
    categories = db.session.query(Product.category).distinct().all()
    return jsonify([cat[0] for cat in categories if cat[0]]), 200

# Order routes
@app.route('/api/orders', methods=['POST'])
@jwt_required()
def create_order():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    order = Order(
        user_id=user_id,
        total_amount=data.get('total_amount'),
        shipping_address=data.get('shipping_address')
    )
    
    db.session.add(order)
    db.session.flush()
    
    for item in data.get('items', []):
        product = Product.query.get(item['product_id'])
        if product and product.stock >= item['quantity']:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item['product_id'],
                quantity=item['quantity'],
                price=product.price
            )
            product.stock -= item['quantity']
            db.session.add(order_item)
        else:
            db.session.rollback()
            return jsonify({'error': f'Insufficient stock for product {item["product_id"]}'}), 400
    
    db.session.commit()
    
    return jsonify({
        'message': 'Order created successfully',
        'order': order.to_dict()
    }), 201

@app.route('/api/orders', methods=['GET'])
@jwt_required()
def get_user_orders():
    user_id = get_jwt_identity()
    orders = Order.query.filter_by(user_id=user_id).order_by(Order.created_at.desc()).all()
    return jsonify([order.to_dict() for order in orders]), 200

@app.route('/api/orders/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    user_id = get_jwt_identity()
    order = Order.query.filter_by(id=order_id, user_id=user_id).first_or_404()
    return jsonify(order.to_dict()), 200

# Triventa Tech AI Chatbot - Advanced NLP-powered conversation
@app.route('/api/chatbot', methods=['POST'])
def chatbot():
    data = request.get_json()
    user_message = data.get('message', '').strip()
    chat_history = data.get('history', [])
    user_id = data.get('user_id', 'anonymous')
    
    if not user_message:
        return jsonify({
            'response': 'Please say something! I\'m here to help you find the perfect tech products.',
            'suggestions': ['Show Laptops', 'Best Smartphones', 'What\'s on Sale?'],
            'powered_by': 'Triventa Tech Ltd'
        }), 200
    
    try:
        # Get all products for context
        products = Product.query.all()
        products_data = [p.to_dict() for p in products]
        
        # Process message with Triventa Tech AI
        result = triventa_chatbot.process_message(
            message=user_message,
            products=products_data,
            user_id=user_id
        )
        
        return jsonify(result), 200
    
    except Exception as e:
        print(f"Triventa AI Error: {str(e)}")
        return jsonify({
            'response': "I apologize for the inconvenience. Let me connect you with our support team at +1 (555) 123-4567 or support@techshop.com",
            'suggestions': ['Browse Products', 'Call Support', 'Try Again'],
            'powered_by': 'Triventa Tech Ltd'
        }), 200

# Root route - Serve the integrated web app
@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

# Shop page
@app.route('/shop', methods=['GET'])
def shop():
    return render_template('shop.html')

# Cart page
@app.route('/cart', methods=['GET'])
def cart():
    return render_template('cart.html')

# Categories page
@app.route('/categories', methods=['GET'])
def categories():
    return render_template('categories.html')

# Deals page
@app.route('/deals', methods=['GET'])
def deals():
    return render_template('deals.html')

# About page
@app.route('/about', methods=['GET'])
def about():
    return render_template('about.html')

# Contact page
@app.route('/contact', methods=['GET'])
def contact():
    return render_template('contact.html')

# Account/Login page
@app.route('/account', methods=['GET'])
def account():
    return render_template('account.html')

# Checkout page
@app.route('/checkout', methods=['GET'])
def checkout():
    return render_template('checkout.html')

# Product detail page
@app.route('/product/<int:product_id>', methods=['GET'])
def product_detail(product_id):
    return render_template('product.html', product_id=product_id)

# Customer Service Pages
@app.route('/help', methods=['GET'])
def help_center():
    return render_template('help.html')

@app.route('/track-order', methods=['GET'])
def track_order():
    return render_template('track-order.html')

@app.route('/returns', methods=['GET'])
def returns():
    return render_template('returns.html')

@app.route('/shipping', methods=['GET'])
def shipping():
    return render_template('shipping.html')

@app.route('/warranty', methods=['GET'])
def warranty():
    return render_template('warranty.html')

@app.route('/store-locator', methods=['GET'])
def store_locator():
    return render_template('store-locator.html')

@app.route('/careers', methods=['GET'])
def careers():
    return render_template('careers.html')

@app.route('/blog', methods=['GET'])
def blog():
    return render_template('blog.html')

# Health check
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
