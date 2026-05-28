# Deployment Guide - Trekking Management Application

## 📦 Local Development Deployment

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### Quick Setup

```bash
# Clone or download the project
cd trekking-management

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### With Sample Data

```bash
# After running app.py once, populate with sample data
python seed_data.py
```

### Access the Application
- URL: http://127.0.0.1:5000
- Admin: admin@trek.com / admin123

---

## 🚀 Production Deployment Options

### Option 1: Using Gunicorn (Recommended for Linux/Mac)

#### Install Gunicorn
```bash
pip install gunicorn
```

#### Run with Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

#### Create systemd service (Linux)
```bash
sudo nano /etc/systemd/system/trekking.service
```

```ini
[Unit]
Description=Trekking Management Application
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/trekking-management
Environment="PATH=/path/to/trekking-management/venv/bin"
ExecStart=/path/to/trekking-management/venv/bin/gunicorn -w 4 -b 0.0.0.0:8000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl start trekking
sudo systemctl enable trekking
```

---

### Option 2: Using Waitress (Cross-platform)

#### Install Waitress
```bash
pip install waitress
```

#### Create run_production.py
```python
from waitress import serve
from app import app

if __name__ == '__main__':
    serve(app, host='0.0.0.0', port=8000)
```

#### Run
```bash
python run_production.py
```

---

### Option 3: Using Docker

#### Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

#### Create docker-compose.yml
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    volumes:
      - ./instance:/app/instance
    environment:
      - FLASK_ENV=production
```

#### Build and Run
```bash
docker-compose up -d
```

---

### Option 4: Deploy to Heroku

#### Create Procfile
```
web: gunicorn app:app
```

#### Create runtime.txt
```
python-3.9.16
```

#### Deploy
```bash
heroku login
heroku create your-trek-app
git push heroku main
heroku open
```

---

### Option 5: Deploy to PythonAnywhere

1. Upload project files
2. Create virtual environment
3. Configure WSGI file:

```python
import sys
path = '/home/yourusername/trekking-management'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

4. Set working directory
5. Reload web app

---

### Option 6: Deploy to AWS EC2

#### Setup EC2 Instance
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3-pip python3-venv nginx -y

# Clone project
git clone your-repo-url
cd trekking-management

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 127.0.0.1:8000 app:app
```

#### Configure Nginx
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /path/to/trekking-management/static;
    }
}
```

---

## 🔧 Production Configuration

### Update config.py for Production

```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///trekking.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Production settings
    DEBUG = False
    TESTING = False
    
    # Session configuration
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Security headers
    SEND_FILE_MAX_AGE_DEFAULT = 31536000
```

### Environment Variables

Create `.env` file:
```bash
SECRET_KEY=your-very-secret-key-here
DATABASE_URL=sqlite:///trekking.db
FLASK_ENV=production
```

Load in app.py:
```python
from dotenv import load_dotenv
load_dotenv()
```

---

## 🔒 Security Checklist for Production

- [ ] Change SECRET_KEY to a strong random value
- [ ] Set DEBUG = False
- [ ] Use HTTPS (SSL certificate)
- [ ] Enable CSRF protection
- [ ] Set secure session cookies
- [ ] Implement rate limiting
- [ ] Add security headers
- [ ] Regular database backups
- [ ] Update dependencies regularly
- [ ] Use environment variables for secrets
- [ ] Implement logging
- [ ] Set up monitoring

---

## 📊 Database Migration for Production

### Using PostgreSQL (Recommended for Production)

#### Install dependencies
```bash
pip install psycopg2-binary
```

#### Update config.py
```python
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
    'postgresql://username:password@localhost/trekking_db'
```

#### Migrate data
```python
# Export from SQLite
sqlite3 instance/trekking.db .dump > backup.sql

# Import to PostgreSQL
psql trekking_db < backup.sql
```

---

## 🔄 Backup Strategy

### Automated Backup Script

Create `backup.sh`:
```bash
#!/bin/bash

BACKUP_DIR="/path/to/backups"
DATE=$(date +%Y%m%d_%H%M%S)
DB_FILE="instance/trekking.db"

# Create backup
cp $DB_FILE $BACKUP_DIR/trekking_$DATE.db

# Keep only last 30 days
find $BACKUP_DIR -name "trekking_*.db" -mtime +30 -delete

echo "Backup completed: trekking_$DATE.db"
```

### Cron Job (Daily at 2 AM)
```bash
crontab -e
```

```
0 2 * * * /path/to/backup.sh
```

---

## 📈 Monitoring & Logging

### Setup Logging

Add to app.py:
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('logs/trekking.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('Trekking Management startup')
```

---

## 🚦 Performance Optimization

### Enable Caching
```bash
pip install Flask-Caching
```

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/treks')
@cache.cached(timeout=300)
def get_treks():
    # Your code here
```

### Database Optimization
```python
# Add indexes to frequently queried columns
class Trek(db.Model):
    __table_args__ = (
        db.Index('idx_status', 'status'),
        db.Index('idx_location', 'location'),
    )
```

---

## 🔍 Health Check Endpoint

Add to app.py:
```python
@app.route('/health')
def health_check():
    try:
        # Check database connection
        db.session.execute('SELECT 1')
        return {'status': 'healthy', 'database': 'connected'}, 200
    except:
        return {'status': 'unhealthy', 'database': 'disconnected'}, 500
```

---

## 📱 SSL/HTTPS Setup

### Using Let's Encrypt (Free)

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Obtain certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo certbot renew --dry-run
```

---

## 🎯 Load Testing

### Using Apache Bench
```bash
ab -n 1000 -c 10 http://your-domain.com/
```

### Using Locust
```bash
pip install locust
```

Create `locustfile.py`:
```python
from locust import HttpUser, task, between

class TrekkingUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def view_treks(self):
        self.client.get("/user/treks")
    
    @task
    def view_dashboard(self):
        self.client.get("/user/dashboard")
```

Run:
```bash
locust -f locustfile.py
```

---

## 📋 Pre-Deployment Checklist

- [ ] All tests passing
- [ ] Database backed up
- [ ] Environment variables configured
- [ ] SECRET_KEY changed
- [ ] DEBUG = False
- [ ] HTTPS enabled
- [ ] Security headers configured
- [ ] Logging enabled
- [ ] Monitoring setup
- [ ] Backup strategy in place
- [ ] Documentation updated
- [ ] Admin credentials changed
- [ ] Error pages customized
- [ ] Performance tested
- [ ] Security audit completed

---

## 🆘 Troubleshooting

### Application won't start
```bash
# Check logs
tail -f logs/trekking.log

# Check Python version
python --version

# Verify dependencies
pip list
```

### Database errors
```bash
# Reset database
rm instance/trekking.db
python app.py
```

### Port already in use
```bash
# Find process
lsof -i :5000

# Kill process
kill -9 <PID>
```

---

## 📞 Support & Maintenance

### Regular Maintenance Tasks

**Daily:**
- Monitor logs for errors
- Check application health
- Verify backups completed

**Weekly:**
- Review user activity
- Check disk space
- Update dependencies

**Monthly:**
- Security audit
- Performance review
- Database optimization
- Backup restoration test

---

## 🎓 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Nginx Documentation](https://nginx.org/en/docs/)

---

**Deployment Complete! 🚀**
