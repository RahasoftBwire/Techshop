# 📘 TechShop - Command Reference

Quick reference for all common commands and operations.

## 🚀 Starting the Application

### Backend (Flask) - PowerShell
```powershell
cd c:\Users\Afronic\Desktop\Bil4
C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe app.py
```

### Backend - Using Batch File
```cmd
Double-click: start-backend.bat
```

### Frontend (React) - PowerShell
```powershell
cd c:\Users\Afronic\Desktop\Bil4\frontend
npm start
```

### Frontend - Using Batch File
```cmd
Double-click: start-frontend.bat
```

## 🛠️ Development Commands

### Python/Backend

**Activate Virtual Environment:**
```powershell
cd c:\Users\Afronic\Desktop\Bil4
.\.venv\Scripts\Activate.ps1
```

**Install Dependencies:**
```powershell
pip install -r requirements.txt
```

**Reset Database:**
```powershell
Remove-Item ecommerce.db
python seed_data.py
```

**Create New Migration:**
```powershell
python seed_data.py
```

**Check Python Version:**
```powershell
python --version
```

**List Installed Packages:**
```powershell
pip list
```

### Node.js/Frontend

**Install Dependencies:**
```powershell
cd frontend
npm install
```

**Start Dev Server:**
```powershell
npm start
```

**Build for Production:**
```powershell
npm run build
```

**Check for Updates:**
```powershell
npm outdated
```

**Update Packages:**
```powershell
npm update
```

## 🔧 Database Commands

### View Database (PowerShell)
```powershell
# Install SQLite browser or use Python
C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe -c "import sqlite3; conn = sqlite3.connect('ecommerce.db'); cursor = conn.cursor(); cursor.execute('SELECT * FROM products'); print(cursor.fetchall())"
```

### Reset Database Completely
```powershell
Remove-Item ecommerce.db -Force
C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe seed_data.py
```

### Backup Database
```powershell
Copy-Item ecommerce.db ecommerce.backup.db
```

## 🧪 Testing Commands

### Test Backend API (PowerShell)
```powershell
# Test health endpoint
Invoke-WebRequest -Uri http://localhost:5000/api/health

# Test products endpoint
Invoke-WebRequest -Uri http://localhost:5000/api/products | Select-Object -Expand Content

# Test register (create test user)
$body = @{
    email = "test@example.com"
    username = "testuser"
    password = "password123"
    full_name = "Test User"
} | ConvertTo-Json

Invoke-WebRequest -Uri http://localhost:5000/api/auth/register -Method POST -Body $body -ContentType "application/json"
```

### cURL Alternative (if installed)
```bash
# Test health
curl http://localhost:5000/api/health

# Test products
curl http://localhost:5000/api/products

# Test register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","username":"testuser","password":"pass123","full_name":"Test User"}'
```

## 📦 Package Management

### Python Dependencies
```powershell
# Add new package
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt
```

### Node.js Dependencies
```powershell
# Add new package
npm install package-name

# Add dev dependency
npm install --save-dev package-name

# Update package.json
# (automatically updated by npm install)
```

## 🔐 Environment Configuration

### Update Environment Variables
```powershell
notepad .env
```

### Environment Variables:
```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///ecommerce.db
OPENAI_API_KEY=your-openai-key
```

## 🐛 Troubleshooting Commands

### Check if Port is in Use
```powershell
# Check port 5000 (Backend)
netstat -ano | findstr :5000

# Check port 3000 (Frontend)
netstat -ano | findstr :3000
```

### Kill Process on Port
```powershell
# Find PID first (from netstat above), then:
Stop-Process -Id [PID] -Force
```

### Clear Node Modules (if issues)
```powershell
cd frontend
Remove-Item -Recurse -Force node_modules
Remove-Item -Force package-lock.json
npm install
```

### Reinstall Python Packages
```powershell
.\.venv\Scripts\pip uninstall -r requirements.txt -y
.\.venv\Scripts\pip install -r requirements.txt
```

## 📊 Monitoring Commands

### View Flask Logs
```powershell
# Logs appear in terminal where Flask is running
# Look for errors, warnings, and request logs
```

### View React Logs
```powershell
# React dev server shows compilation errors
# Browser console shows runtime errors (F12)
```

### Check Database Size
```powershell
Get-Item ecommerce.db | Select-Object Name, Length
```

## 🔄 Git Commands (if using version control)

### Initialize Repository
```powershell
git init
git add .
git commit -m "Initial commit: TechShop e-commerce platform"
```

### Create .gitignore
```powershell
@"
.venv/
__pycache__/
*.pyc
.env
ecommerce.db
node_modules/
frontend/build/
frontend/.env.local
.DS_Store
"@ | Out-File -FilePath .gitignore -Encoding utf8
```

### Common Git Operations
```powershell
git status
git add .
git commit -m "Description of changes"
git log --oneline
```

## 📈 Performance Commands

### Check Backend Response Time
```powershell
Measure-Command { Invoke-WebRequest -Uri http://localhost:5000/api/products }
```

### Analyze Bundle Size (Frontend)
```powershell
cd frontend
npm run build
# Check build/static folder sizes
```

## 🔍 Debugging Commands

### Python Debug Mode (Already Enabled)
```python
# In app.py, debug mode is on:
# app.run(debug=True)
```

### React DevTools
```
Install React DevTools browser extension
Press F12 → React tab
```

### Check Logs
```powershell
# Flask prints to console
# React shows in browser console (F12)
```

## 📝 Quick Scripts

### Create Test User via Python
```powershell
C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe -c @"
from app import app, db
from models import User

with app.app_context():
    user = User(email='demo@test.com', username='demo', full_name='Demo User')
    user.set_password('demo123')
    db.session.add(user)
    db.session.commit()
    print('Demo user created!')
"@
```

### Count Products in Database
```powershell
C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe -c @"
from app import app, db
from models import Product

with app.app_context():
    count = Product.query.count()
    print(f'Total products: {count}')
"@
```

## 🎯 Production Commands (Future)

### Build Frontend for Production
```powershell
cd frontend
npm run build
```

### Run Flask with Gunicorn (Production)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Set Production Environment
```env
FLASK_ENV=production
DATABASE_URL=postgresql://user:pass@host:5432/dbname
```

## 💡 Useful Aliases (Add to PowerShell Profile)

```powershell
# Open: notepad $PROFILE

# Add these functions:
function backend { cd c:\Users\Afronic\Desktop\Bil4; C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe app.py }
function frontend { cd c:\Users\Afronic\Desktop\Bil4\frontend; npm start }
function reset-db { Remove-Item c:\Users\Afronic\Desktop\Bil4\ecommerce.db -Force; C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe c:\Users\Afronic\Desktop\Bil4\seed_data.py }
```

After adding, reload: `. $PROFILE`

---

## 📚 Additional Resources

- Flask Docs: https://flask.palletsprojects.com/
- React Docs: https://react.dev/
- SQLAlchemy Docs: https://docs.sqlalchemy.org/
- OpenAI API: https://platform.openai.com/docs

---

**Pro Tip:** Keep this file open while developing for quick command reference!
