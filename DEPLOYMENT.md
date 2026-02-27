# 🚀 Render Deployment Guide

## PromptCraft 2026 - Student HyperText Certificate System

### 📋 Quick Deployment Steps

#### 1. **Prepare Your Repository**
   
   Make sure all these files are in your Git repository:
   ```
   ✅ requirements.txt
   ✅ build.sh
   ✅ render.yaml (optional)
   ✅ manage.py
   ✅ All your Django files
   ```

#### 2. **Push to GitHub/GitLab**

   ```bash
   git add .
   git commit -m "Add Render deployment configuration"
   git push origin main
   ```

#### 3. **Configure Render**

   Go to [Render Dashboard](https://dashboard.render.com/) and:

   1. Click **"New +"** → **"Web Service"**
   2. Connect your Git repository
   3. **Configure settings:**

   ```
   Name: student-hypertext-system (or your choice)
   Region: Oregon (or closest to you)
   Branch: main
   Runtime: Python 3
   Build Command: ./build.sh
   Start Command: gunicorn mlproject.wsgi:application --bind 0.0.0.0:$PORT
   Plan: Free
   ```

#### 4. **Environment Variables**

   Add these in Render dashboard:

   ```
   DEBUG = False
   SECRET_KEY = (auto-generated or create your own)
   ALLOWED_HOSTS = your-app-name.onrender.com
   PYTHON_VERSION = 3.11.0
   ```

#### 5. **Deploy!**

   Click **"Create Web Service"** and wait for deployment (5-10 minutes first time)

---

## 🔧 Manual Configuration (If render.yaml doesn't work)

### Build Command:
```bash
pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate && python manage.py load_students
```

### Start Command:
```bash
gunicorn mlproject.wsgi:application --bind 0.0.0.0:$PORT
```

---

## 🌐 After Deployment

Your app will be available at:
```
https://your-app-name.onrender.com/students/
```

### Test URLs:
- **Students List:** `https://your-app-name.onrender.com/students/`
- **Home:** `https://your-app-name.onrender.com/`
- **Admin:** `https://your-app-name.onrender.com/admin/`

---

## 🔍 Troubleshooting

### If you see "No open ports detected":

1. **Check Start Command:**
   ```bash
   gunicorn mlproject.wsgi:application --bind 0.0.0.0:$PORT
   ```

2. **Verify requirements.txt includes:**
   ```
   gunicorn>=21.2.0
   whitenoise>=6.6.0
   ```

3. **Check settings.py:**
   ```python
   ALLOWED_HOSTS = ['*']  # or specific domain
   ```

### If static files don't load:

1. **Run collectstatic in build:**
   ```bash
   python manage.py collectstatic --no-input
   ```

2. **Check settings.py has:**
   ```python
   STATIC_ROOT = BASE_DIR / 'staticfiles'
   STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
   ```

### If database is empty:

Run in Render Shell:
```bash
python manage.py load_students
```

---

## 📊 What's Deployed

✅ **Django Application** with:
- Student Certificate System (17 students)
- House Price Predictor (ML model)
- Beautiful UI with gradients
- Responsive design

✅ **Production Ready:**
- Gunicorn WSGI server
- WhiteNoise for static files
- SQLite database (included)
- All migrations applied
- Student data loaded

---

## 🎯 Competition Access

**Share this URL with judges:**
```
https://your-app-name.onrender.com/students/
```

**Features to show:**
1. 17 students with certificates
2. Hypertext format: `ROLLNO_XX_CERTIFICATE`
3. Google Drive integration
4. Beautiful gradient UI
5. Certificate previews

---

## 🔐 Security Notes

For production:
1. Set `DEBUG = False` in environment variables
2. Use strong `SECRET_KEY`
3. Limit `ALLOWED_HOSTS` to your domain
4. Consider PostgreSQL instead of SQLite for better performance

---

## 📝 Render Configuration Files

### build.sh
```bash
#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py load_students
```

### Start Command
```bash
gunicorn mlproject.wsgi:application --bind 0.0.0.0:$PORT
```

---

## ✨ Success Checklist

Before going live:
- [ ] All files pushed to Git
- [ ] build.sh is executable (`chmod +x build.sh` on Unix)
- [ ] requirements.txt includes gunicorn and whitenoise
- [ ] Environment variables set in Render
- [ ] Start command uses 0.0.0.0:$PORT
- [ ] ALLOWED_HOSTS configured
- [ ] Test the /students/ URL

---

## 🎉 Your App is Live!

Once deployed, your PromptCraft 2026 submission will be accessible worldwide!

**Need help?** Check Render logs in the dashboard for any errors.
