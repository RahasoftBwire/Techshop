# 🛒 TechShop - AI-Powered Electronics E-commerce Platform

A full-stack e-commerce web application for selling electronic products, featuring AI-powered chatbot assistance, user authentication, shopping cart, and order management.

## ✨ Features

### Frontend (React)
- 🎨 **Modern, Responsive Design** - Beautiful gradient UI with smooth animations
- 🛍️ **Product Catalog** - Browse electronics by category with search functionality
- 🔍 **Product Details** - Detailed product pages with specifications and ratings
- 🛒 **Shopping Cart** - Add, remove, and update product quantities
- 💳 **Checkout System** - Secure checkout with shipping and payment forms
- 📦 **Order History** - View past orders with status tracking
- 🤖 **AI Chatbot** - OpenAI-powered assistant for product recommendations
- 🔐 **Authentication** - User registration and login with JWT tokens

### Backend (Python/Flask)
- 🐍 **Flask REST API** - Clean, RESTful API architecture
- 🗄️ **SQLAlchemy ORM** - PostgreSQL/SQLite database support
- 🔒 **JWT Authentication** - Secure token-based authentication
- 🤖 **OpenAI Integration** - GPT-powered chatbot for customer support
- 📊 **Product Management** - CRUD operations for products
- 🛍️ **Order Processing** - Complete order management system

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to the project directory:**
```powershell
cd c:\Users\Afronic\Desktop\Bil4
```

2. **Create a virtual environment:**
```powershell
python -m venv venv
```

3. **Activate the virtual environment:**
```powershell
.\venv\Scripts\Activate.ps1
```

4. **Install Python dependencies:**
```powershell
pip install -r requirements.txt
```

5. **Set up environment variables:**
```powershell
Copy-Item .env.example .env
```

Then edit `.env` and add your configuration:
```
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
DATABASE_URL=sqlite:///ecommerce.db
OPENAI_API_KEY=your-openai-api-key-here
```

6. **Initialize the database and seed data:**
```powershell
python seed_data.py
```

7. **Run the Flask backend:**
```powershell
python app.py
```

Backend will be running at `http://localhost:5000`

### Frontend Setup

1. **Open a new terminal and navigate to frontend:**
```powershell
cd c:\Users\Afronic\Desktop\Bil4\frontend
```

2. **Install dependencies:**
```powershell
npm install
```

3. **Start the React development server:**
```powershell
npm start
```

Frontend will open automatically at `http://localhost:3000`

## 📁 Project Structure

```
Bil4/
├── app.py                    # Flask application entry point
├── config.py                 # Configuration settings
├── models.py                 # SQLAlchemy database models
├── seed_data.py              # Database seeding script
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── ecommerce.db             # SQLite database (auto-generated)
│
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── components/
    │   │   ├── Chatbot.js           # AI chatbot widget
    │   │   └── Chatbot.css
    │   ├── pages/
    │   │   ├── HomePage.js          # Product listing page
    │   │   ├── HomePage.css
    │   │   ├── ProductPage.js       # Product details page
    │   │   ├── ProductPage.css
    │   │   ├── CartPage.js          # Shopping cart
    │   │   ├── CartPage.css
    │   │   ├── CheckoutPage.js      # Checkout flow
    │   │   ├── CheckoutPage.css
    │   │   ├── OrdersPage.js        # Order history
    │   │   ├── OrdersPage.css
    │   │   ├── LoginPage.js         # User login
    │   │   ├── RegisterPage.js      # User registration
    │   │   └── AuthPages.css
    │   ├── api.js                   # API client
    │   ├── App.js                   # Main app component
    │   ├── App.css
    │   ├── index.js
    │   └── index.css
    └── package.json
```

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user (requires JWT)

### Products
- `GET /api/products` - Get all products (supports ?category= and ?search= params)
- `GET /api/products/:id` - Get single product
- `GET /api/products/categories` - Get all categories

### Orders
- `POST /api/orders` - Create new order (requires JWT)
- `GET /api/orders` - Get user's orders (requires JWT)
- `GET /api/orders/:id` - Get single order (requires JWT)

### Chatbot
- `POST /api/chatbot` - Send message to AI assistant

## 🎨 Technology Stack

### Frontend
- **React 18** - UI library
- **React Router 6** - Client-side routing
- **Axios** - HTTP client
- **Lucide React** - Icon library
- **CSS3** - Modern styling with gradients and animations

### Backend
- **Flask 3.0** - Web framework
- **SQLAlchemy** - ORM
- **Flask-JWT-Extended** - JWT authentication
- **Flask-CORS** - Cross-origin resource sharing
- **bcrypt** - Password hashing
- **OpenAI API** - AI chatbot integration

## 🎯 Key Features Explained

### AI Chatbot
The chatbot uses OpenAI's GPT-3.5-turbo to provide intelligent product recommendations and answer customer questions. It has context about available products and can help users find what they need.

### Authentication Flow
- Users register with email, username, and password
- Passwords are hashed using bcrypt
- JWT tokens are issued upon login (7-day expiry)
- Protected routes require valid JWT in Authorization header

### Shopping Cart
- Cart persists in localStorage
- Automatic quantity validation against stock
- Real-time price calculations
- Free shipping on orders over $50

### Order Management
- Complete checkout with shipping and payment forms
- Order history with status tracking
- Stock automatically decrements on order placement

## 🔐 Security Features

- Password hashing with bcrypt
- JWT token authentication
- CORS protection
- Input validation
- SQL injection protection via ORM

## 🎨 Design Highlights

- **Modern Gradient UI** - Purple gradient theme with smooth transitions
- **Responsive Design** - Mobile-first approach, works on all devices
- **Smooth Animations** - Hover effects, slide-ins, and fade transitions
- **Glassmorphism** - Backdrop blur effects for modern look
- **Accessibility** - Semantic HTML and proper contrast ratios

## 📝 Sample Data

The application comes pre-loaded with 12 electronics products including:
- Laptops (MacBook Pro, Dell XPS, ASUS ROG)
- Smartphones (iPhone 15 Pro, Samsung Galaxy S24, Google Pixel 8)
- Tablets (iPad Pro, Surface Pro)
- Accessories (Sony headphones, Logitech mouse, AirPods Pro)
- Monitors (Samsung Odyssey G9)

## 🚀 Deployment

### Backend (Python)
- Deploy to Heroku, Railway, or any Python hosting
- Set environment variables in production
- Use PostgreSQL for production database
- Enable HTTPS

### Frontend (React)
- Build: `npm run build`
- Deploy to Vercel, Netlify, or any static hosting
- Update API URL in production build

## 🔧 Configuration

### OpenAI API Key (Optional)
The chatbot requires an OpenAI API key. If not provided, it will use fallback responses. Get your key from https://platform.openai.com/api-keys

### Database
Default: SQLite (development)
Production: PostgreSQL (recommended)

Change `DATABASE_URL` in `.env` for different database.

## 🐛 Troubleshooting

**Issue: Backend not starting**
- Ensure virtual environment is activated
- Check all dependencies are installed: `pip list`
- Verify `.env` file exists with correct values

**Issue: Frontend not connecting to backend**
- Ensure backend is running on port 5000
- Check CORS settings in `app.py`
- Verify proxy setting in `frontend/package.json`

**Issue: Database errors**
- Delete `ecommerce.db` and run `python seed_data.py` again
- Check SQLAlchemy connection string

## 📄 License

MIT License - feel free to use this project for learning or commercial purposes.

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

## 📧 Support

For questions or issues, please open a GitHub issue or contact the development team.

---

**Built with ❤️ using React and Flask**
