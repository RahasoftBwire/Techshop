# 🏗️ TechShop Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                     http://localhost:3000                        │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      REACT FRONTEND                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   HomePage   │  │ ProductPage  │  │   CartPage   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ CheckoutPage │  │  OrdersPage  │  │  Auth Pages  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────────────────────────────────────────┐           │
│  │           Chatbot Component (Floating)            │           │
│  └──────────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ REST API (Axios)
                              │ JWT Bearer Token
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK BACKEND                               │
│                   http://localhost:5000                          │
│  ┌─────────────────────────────────────────────────────┐        │
│  │                   API ROUTES                         │        │
│  │  • /api/products                                     │        │
│  │  • /api/products/:id                                 │        │
│  │  • /api/auth/register                                │        │
│  │  • /api/auth/login                                   │        │
│  │  • /api/orders                                       │        │
│  │  • /api/chatbot                                      │        │
│  └─────────────────────────────────────────────────────┘        │
│               │                              │                   │
│               │                              │                   │
│               ▼                              ▼                   │
│  ┌─────────────────────┐      ┌─────────────────────┐          │
│  │   Authentication     │      │  Business Logic     │          │
│  │  • JWT Tokens        │      │  • Product Mgmt     │          │
│  │  • bcrypt Hashing    │      │  • Order Processing │          │
│  └─────────────────────┘      │  • Cart Operations  │          │
│                                └─────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ SQLAlchemy ORM
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      SQLite DATABASE                             │
│                     ecommerce.db                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │  Users   │  │ Products │  │  Orders  │  │OrderItems│       │
│  │          │  │          │  │          │  │          │       │
│  │ • id     │  │ • id     │  │ • id     │  │ • id     │       │
│  │ • email  │  │ • name   │  │ • user_id│  │ • order  │       │
│  │ • pass   │  │ • price  │  │ • total  │  │ • product│       │
│  │ • name   │  │ • stock  │  │ • status │  │ • qty    │       │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │
└─────────────────────────────────────────────────────────────────┘

                              │
                              │ External API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      OPENAI API                                  │
│                   GPT-3.5 Turbo                                  │
│  • Product recommendations                                       │
│  • Customer support                                              │
│  • Natural language queries                                      │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Examples

### 1. User Registration Flow
```
User Form → POST /api/auth/register → Hash Password (bcrypt)
   → Save to Users Table → Generate JWT → Return Token + User Data
   → Store in localStorage → Redirect to Home
```

### 2. Product Browsing Flow
```
HomePage Load → GET /api/products?category=Laptops
   → Query Products Table → Return JSON Array
   → Render Product Cards → Display to User
```

### 3. Add to Cart Flow
```
Click "Add to Cart" → Update React State → Save to localStorage
   → Update Cart Badge → Show Confirmation
```

### 4. Checkout Flow
```
Submit Checkout Form → POST /api/orders (with JWT)
   → Validate Token → Check Stock Availability
   → Create Order Record → Create OrderItem Records
   → Update Product Stock → Return Order Confirmation
   → Clear Cart → Redirect to Orders Page
```

### 5. AI Chatbot Flow
```
User Types Message → POST /api/chatbot
   → Load Product Context → Call OpenAI API
   → Get GPT Response → Return to Frontend
   → Display in Chat Bubble
```

## Component Relationships

```
App.js (Root)
├── Navbar (persistent)
│   ├── Logo → Home
│   ├── Cart Icon (with badge)
│   └── User Menu / Auth Links
│
├── Routes
│   ├── HomePage
│   │   ├── Hero Section
│   │   ├── Category Filters
│   │   └── Product Grid
│   │       └── Product Cards
│   │
│   ├── ProductPage
│   │   ├── Product Image
│   │   ├── Product Details
│   │   ├── Specifications
│   │   └── Add to Cart
│   │
│   ├── CartPage
│   │   ├── Cart Items List
│   │   └── Order Summary
│   │
│   ├── CheckoutPage
│   │   ├── Shipping Form
│   │   ├── Payment Form
│   │   └── Order Summary
│   │
│   ├── OrdersPage
│   │   └── Order Cards
│   │
│   ├── LoginPage
│   │   └── Login Form
│   │
│   └── RegisterPage
│       └── Registration Form
│
└── Chatbot (floating widget)
    ├── Message List
    └── Input Box
```

## State Management

### Global State (App.js)
- `user` - Current user object
- `cart` - Shopping cart items
- `showChatbot` - Chatbot visibility

### Persistent Storage
- `localStorage.token` - JWT authentication token
- `localStorage.user` - User information
- `localStorage.cart` - Cart items

### API State (per page)
- `products` - Product list
- `categories` - Category list
- `orders` - User orders
- `loading` - Loading indicators
- `error` - Error messages

## Security Layers

```
┌─────────────────────────────────────────────┐
│         Frontend Security                    │
│  • Input validation                          │
│  • JWT token storage                         │
│  • Protected routes                          │
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│         Network Security                     │
│  • HTTPS (production)                        │
│  • CORS configuration                        │
│  • JWT Bearer tokens                         │
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│         Backend Security                     │
│  • JWT validation                            │
│  • Password hashing (bcrypt)                 │
│  • SQL injection prevention (ORM)            │
│  • Environment variables                     │
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│         Database Security                    │
│  • Hashed passwords                          │
│  • Foreign key constraints                   │
│  • Transaction integrity                     │
└─────────────────────────────────────────────┘
```

## Technology Stack Layers

```
┌──────────────────────────────────────────────┐
│           Presentation Layer                  │
│  React, CSS3, Lucide Icons                   │
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│           Application Layer                   │
│  React Router, Axios, State Management       │
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│              API Layer                        │
│  Flask REST API, CORS, JWT                   │
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│           Business Logic Layer                │
│  Python Functions, OpenAI Integration        │
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│            Data Access Layer                  │
│  SQLAlchemy ORM, Models                      │
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│            Database Layer                     │
│  SQLite (dev) / PostgreSQL (prod)            │
└──────────────────────────────────────────────┘
```

## Deployment Architecture (Future)

```
┌─────────────────┐     ┌─────────────────┐
│  Vercel/Netlify │     │  Heroku/Railway │
│  (React Build)  │────▶│  (Flask API)    │
└─────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌─────────────┐
                        │ PostgreSQL  │
                        │  Database   │
                        └─────────────┘
```

---

This architecture provides a clear separation of concerns, scalability, and maintainability for the TechShop e-commerce platform.
