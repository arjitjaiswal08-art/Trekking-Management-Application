# Deploy to GitHub - Step by Step Guide

## 🚀 Push Your Code to GitHub

Your repository is already created at:
**https://github.com/arjitjaiswal08-art/Trekking-Management-Application**

### Step 1: Initialize Git (if not already done)

```bash
cd /Users/arjitjaiswal/Desktop/kito_mad1_treak
git init
```

### Step 2: Add All Files

```bash
git add .
```

### Step 3: Commit Your Changes

```bash
git commit -m "Initial commit - Complete Trekking Management Application"
```

### Step 4: Add Remote Repository

```bash
git remote add origin https://github.com/arjitjaiswal08-art/Trekking-Management-Application.git
```

If remote already exists, update it:
```bash
git remote set-url origin https://github.com/arjitjaiswal08-art/Trekking-Management-Application.git
```

### Step 5: Push to GitHub

```bash
git branch -M main
git push -u origin main
```

---

## 🌐 Deploy to Render (Free Hosting)

Render is a great free alternative to Heroku.

### Step 1: Create Render Account
1. Go to https://render.com
2. Sign up with your GitHub account

### Step 2: Create New Web Service
1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Select "Trekking-Management-Application"

### Step 3: Configure Service
- **Name:** trekking-management-app
- **Environment:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`
- **Instance Type:** Free

### Step 4: Add Environment Variables
Click "Advanced" and add:
- `SECRET_KEY` = `your-secret-key-here-change-this`
- `PYTHON_VERSION` = `3.11.0`

### Step 5: Deploy
Click "Create Web Service" and wait for deployment (5-10 minutes)

Your app will be live at: `https://trekking-management-app.onrender.com`

---

## 🚀 Deploy to Railway (Alternative)

### Step 1: Create Railway Account
1. Go to https://railway.app
2. Sign up with GitHub

### Step 2: Deploy
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Choose "Trekking-Management-Application"
4. Railway will auto-detect Flask and deploy

### Step 3: Add Environment Variable
- Go to Variables tab
- Add `SECRET_KEY` = `your-secret-key-here`

Your app will be live at: `https://your-app.railway.app`

---

## 🌍 Deploy to PythonAnywhere (Free)

### Step 1: Create Account
1. Go to https://www.pythonanywhere.com
2. Create a free account

### Step 2: Upload Code
1. Go to "Files" tab
2. Upload your project files or clone from GitHub:
```bash
git clone https://github.com/arjitjaiswal08-art/Trekking-Management-Application.git
```

### Step 3: Create Virtual Environment
In Bash console:
```bash
cd Trekking-Management-Application
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 4: Configure Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select Python 3.10

### Step 5: Configure WSGI File
Edit `/var/www/yourusername_pythonanywhere_com_wsgi.py`:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/Trekking-Management-Application'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables
os.environ['SECRET_KEY'] = 'your-secret-key-here'

# Import Flask app
from app import app as application
```

### Step 6: Set Virtual Environment
In Web tab, set:
- Virtual environment: `/home/yourusername/Trekking-Management-Application/venv`

### Step 7: Reload
Click "Reload" button

Your app will be live at: `https://yourusername.pythonanywhere.com`

---

## 📝 Important Notes

### Database
- The SQLite database will be created automatically on first run
- For production, consider using PostgreSQL (available on Render/Railway)

### Admin Account
- Default admin is created automatically: `admin@trek.com` / `admin123`
- **IMPORTANT:** Change the admin password after first login!

### Environment Variables
Always set these in production:
- `SECRET_KEY` - Use a strong random key
- `DATABASE_URL` - If using PostgreSQL

### Security Checklist
- [ ] Change SECRET_KEY in production
- [ ] Change admin password
- [ ] Set DEBUG=False (already done in app.py for production)
- [ ] Use HTTPS (automatic on Render/Railway)
- [ ] Regular backups of database

---

## 🔧 Troubleshooting

### Port Issues
If deployment fails due to port, the app automatically uses `PORT` environment variable.

### Database Issues
If database doesn't initialize:
1. Check logs in hosting platform
2. Ensure `instance/` directory is writable
3. Database is created automatically on first run

### Module Not Found
Ensure `requirements.txt` is complete and properly formatted.

---

## 📊 Post-Deployment

### Test Your Deployment
1. Visit your deployed URL
2. Login as admin
3. Create a test trek
4. Register a test user
5. Book a trek

### Monitor Your App
- Check logs regularly
- Monitor database size
- Set up uptime monitoring (e.g., UptimeRobot)

---

## 🎉 Success!

Your Trekking Management Application is now live and accessible to the world!

**Share your app:**
- GitHub: https://github.com/arjitjaiswal08-art/Trekking-Management-Application
- Live URL: (your deployment URL)

---

**Need Help?** Check the main README.md or DEPLOYMENT.md for more details.
