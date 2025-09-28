# 🚀 Deploy Your Django Quiz App

## Quick Deploy Options (Free for Students)

### Option 1: Railway (Recommended)

1. **Push to GitHub**:

   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/django-quiz.git
   git push -u origin main
   ```

2. **Deploy on Railway**:

   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway auto-detects Django and deploys!

3. **Set Environment Variables**:
   - In Railway dashboard, go to Variables tab
   - Add: `SECRET_KEY` (generate a new one)
   - Add: `DEBUG=False`
   - Add: `ALLOWED_HOSTS=your-app-name.railway.app`

### Option 2: Render

1. **Push to GitHub** (same as above)

2. **Deploy on Render**:

   - Go to [render.com](https://render.com)
   - Sign up with GitHub
   - Click "New" → "Web Service"
   - Connect your repository
   - Choose "Django" template
   - Set build command: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - Set start command: `gunicorn quiz_project.wsgi`

3. **Set Environment Variables**:
   - In Render dashboard, go to Environment tab
   - Add: `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS=your-app-name.onrender.com`

### Option 3: PythonAnywhere (Student-Friendly)

1. **Sign up** at [pythonanywhere.com](https://pythonanywhere.com) with student email
2. **Upload files** via Files tab
3. **Create Web App** → Choose Django
4. **Configure** settings and URLs
5. **Run migrations** in Bash console

## Environment Variables to Set

```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com
```

## Generate a New Secret Key

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

## After Deployment

1. **Create superuser**:

   ```bash
   python manage.py createsuperuser
   ```

2. **Access your app**:
   - Main quiz: `https://your-app.com/q/`
   - Admin: `https://your-app.com/admin/`
   - Login: `https://your-app.com/accounts/login/`

## Troubleshooting

- **Static files not loading**: Check `STATICFILES_STORAGE` setting
- **Database errors**: Run migrations after deployment
- **Permission errors**: Check file permissions in deployment platform
- **Import errors**: Ensure all dependencies are in `requirements.txt`

## Student Benefits

- **GitHub Student Pack**: Free credits for Heroku, DigitalOcean, etc.
- **Educational discounts**: Many platforms offer student pricing
- **Free tiers**: Most platforms have generous free tiers for learning

Happy deploying! 🎉
