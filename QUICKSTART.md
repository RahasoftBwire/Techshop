# 🚀 Quick Start Guide - TechShop

## ✅ Backend is Already Running!

Your Flask backend is live at: **http://localhost:5000**

## 🎯 Next Steps

### Start the Frontend (React)

Open a **new PowerShell terminal** and run:

```powershell
cd c:\Users\Afronic\Desktop\Bil4\frontend
npm install
npm start
```

The React app will open automatically at **http://localhost:3000**

## 🔑 Test Accounts

You can register a new account or use the app features:

### Test the App:
1. **Browse Products** - View electronics catalog
2. **Register** - Create a new account
3. **Login** - Sign in with your account
4. **Add to Cart** - Add products to your cart
5. **Checkout** - Complete an order
6. **View Orders** - See your order history
7. **Chat with AI** - Click the chatbot button (bottom-right)

## 📝 Features Available

✅ **12 Pre-loaded Products** including:
- Laptops (MacBook Pro, Dell XPS, ASUS ROG)
- Smartphones (iPhone 15 Pro, Samsung Galaxy S24, Google Pixel 8)
- Tablets, Monitors, and Accessories

✅ **Full E-commerce Flow:**
- Product browsing with search and filters
- Shopping cart with quantity management
- Secure checkout process
- Order history and tracking

✅ **AI Chatbot:**
- Product recommendations
- Customer support
- Smart product search

✅ **Authentication:**
- User registration
- Secure login with JWT tokens
- Password encryption

## 🎨 Technology Stack

**Backend (Running):**
- ✅ Flask REST API
- ✅ SQLite Database (12 products seeded)
- ✅ JWT Authentication
- ✅ OpenAI Integration (optional)

**Frontend (To Start):**
- React 18
- Modern gradient UI
- Responsive design
- Real-time cart management

## 🔧 Configuration

### Add OpenAI API Key (Optional)

To enable the AI chatbot with real GPT responses:

1. Get your API key from: https://platform.openai.com/api-keys
2. Edit `c:\Users\Afronic\Desktop\Bil4\.env`
3. Update: `OPENAI_API_KEY=your-actual-api-key-here`
4. Restart the backend

Without an API key, the chatbot uses fallback responses.

## 🌐 API Endpoints

Base URL: `http://localhost:5000/api`

### Products
- `GET /products` - Get all products
- `GET /products/:id` - Get product details
- `GET /products/categories` - Get categories

### Auth
- `POST /auth/register` - Register user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user

### Orders (requires login)
- `POST /orders` - Create order
- `GET /orders` - Get user orders

### Chatbot
- `POST /chatbot` - Send message to AI

## 🐛 Troubleshooting

**Backend not accessible?**
- Check if Flask is running in the terminal
- Look for "Running on http://127.0.0.1:5000"

**Frontend won't start?**
- Make sure Node.js is installed: `node --version`
- Install dependencies: `npm install`

**Database issues?**
- Delete `ecommerce.db` and re-run: `python seed_data.py`

## 📚 Project Files

```
c:\Users\Afronic\Desktop\Bil4\
├── app.py               # Flask backend (RUNNING ✓)
├── models.py            # Database models
├── config.py            # Configuration
├── seed_data.py         # Sample data
├── .env                 # Environment variables
├── ecommerce.db         # SQLite database (12 products)
├── README.md            # Full documentation
└── frontend/            # React app (START THIS NEXT)
```

## 🎉 You're Ready!

1. Backend: ✅ **Running on port 5000**
2. Database: ✅ **Seeded with 12 products**
3. Environment: ✅ **Configured**

**Next:** Start the frontend with the commands above!

---

Need help? Check the full `README.md` for detailed documentation.
