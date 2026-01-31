# Deployment Guide for SkillMap India

This guide covers deploying SkillMap India to production using free/low-cost hosting services.

## Table of Contents
1. [Database Setup (Supabase)](#database-setup)
2. [Backend Deployment (Render)](#backend-deployment)
3. [Frontend Deployment (Vercel)](#frontend-deployment)
4. [Environment Configuration](#environment-configuration)
5. [Post-Deployment](#post-deployment)

---

## Database Setup (Supabase)

### Step 1: Create Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Sign up / Log in
3. Click "New Project"
4. Choose organization and enter:
   - **Name**: skillmap-india-db
   - **Database Password**: Generate a strong password
   - **Region**: Choose closest to your target users (e.g., Mumbai for India)
5. Click "Create new project"

### Step 2: Get Connection String

1. Once project is created, go to **Settings** → **Database**
2. Find "Connection string" section
3. Copy the **URI** format:
   ```
   postgresql://postgres:[YOUR-PASSWORD]@db.xxx.supabase.co:5432/postgres
   ```
4. Save this for later use

### Step 3: Initialize Database

You have two options:

#### Option A: Using Supabase SQL Editor
1. Go to **SQL Editor** in Supabase dashboard
2. Copy the contents of `backend/models.py` table definitions
3. Convert to SQL CREATE statements
4. Run the SQL to create tables

#### Option B: Using Python Script (Recommended)
1. Install PostgreSQL client locally
2. Update DATABASE_URL in `.env` to Supabase connection string
3. Run:
   ```bash
   cd backend
   python -c "from database import init_db; init_db()"
   python seed_data.py
   ```

---

## Backend Deployment (Render)

### Step 1: Prepare Repository

1. Push your code to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/skillmap-india.git
   git push -u origin main
   ```

### Step 2: Create Render Account

1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Authorize Render to access your repositories

### Step 3: Create Web Service

1. Click "New +" → "Web Service"
2. Connect your `skillmap-india` repository
3. Configure:
   - **Name**: skillmap-india-api
   - **Environment**: Python 3
   - **Region**: Oregon (or closest to India if available)
   - **Branch**: main
   - **Root Directory**: backend
   - **Build Command**: 
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```bash
     uvicorn main:app --host 0.0.0.0 --port $PORT
     ```
   - **Plan**: Free

### Step 4: Add Environment Variables

In Render dashboard, go to **Environment** tab and add:

```
DATABASE_URL = [Your Supabase connection string]
OPENAI_API_KEY = [Your OpenAI API key]
APP_ENV = production
DEBUG = False
CORS_ORIGINS = https://your-frontend-domain.vercel.app
```

### Step 5: Deploy

1. Click "Create Web Service"
2. Wait for deployment (5-10 minutes)
3. Your API will be live at `https://skillmap-india-api.onrender.com`

---

## Frontend Deployment (Vercel)

### Step 1: Install Vercel CLI (Optional)

```bash
npm install -g vercel
```

### Step 2: Deploy via Vercel Dashboard

1. Go to [vercel.com](https://vercel.com)
2. Sign up with GitHub
3. Click "Add New..." → "Project"
4. Import your `skillmap-india` repository
5. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: frontend
   - **Build Command**: `npm run build`
   - **Output Directory**: dist
   - **Install Command**: `npm install`

### Step 3: Add Environment Variables

In Vercel project settings, add:

```
VITE_API_URL = https://skillmap-india-api.onrender.com/api
VITE_APP_ENV = production
```

### Step 4: Deploy

1. Click "Deploy"
2. Wait for build (2-5 minutes)
3. Your app will be live at `https://skillmap-india.vercel.app`

### Step 5: Custom Domain (Optional)

1. Go to **Settings** → **Domains**
2. Add your custom domain
3. Follow DNS configuration instructions

---

## Environment Configuration

### Production Environment Variables

#### Backend (.env on Render)
```env
DATABASE_URL=postgresql://postgres:PASSWORD@db.xxx.supabase.co:5432/postgres
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
APP_ENV=production
DEBUG=False
SECRET_KEY=your-super-secret-production-key-here-change-this
CORS_ORIGINS=https://skillmap-india.vercel.app
```

#### Frontend (Environment Variables on Vercel)
```env
VITE_API_URL=https://skillmap-india-api.onrender.com/api
VITE_APP_ENV=production
```

---

## Post-Deployment

### 1. Initialize Database

After backend is deployed, initialize and seed the database:

```bash
# Using Render Shell (in Render dashboard → Shell tab)
python -c "from database import init_db; init_db()"
python seed_data.py
```

### 2. Test API

```bash
curl https://skillmap-india-api.onrender.com/health
# Should return: {"status": "healthy", "service": "SkillMap India API"}
```

### 3. Test Frontend

Visit your Vercel URL and complete onboarding flow

### 4. Monitor Logs

- **Backend**: Check Render logs for errors
- **Frontend**: Check Vercel deployment logs
- **Database**: Monitor Supabase dashboard

---

## Troubleshooting

### Backend Issues

**Problem**: Database connection fails
- **Solution**: Check Supabase connection string format
- Ensure IP whitelist is disabled in Supabase (allow all connections)

**Problem**: OpenAI API errors
- **Solution**: Verify API key is valid and has credits
- Check if API key has correct permissions

**Problem**: CORS errors
- **Solution**: Update CORS_ORIGINS to include your frontend URL
- Restart Render service after changing env vars

### Frontend Issues

**Problem**: API requests fail
- **Solution**: Check VITE_API_URL is correct
- Ensure backend is running and accessible

**Problem**: Build fails
- **Solution**: Check Node version compatibility
- Clear cache and rebuild: `npm clean-install`

---

## Cost Breakdown

### Free Tier Limits

| Service | Free Tier | Limits |
|---------|-----------|--------|
| **Supabase** | Free | 500MB database, 2GB bandwidth |
| **Render** | Free | 750 hours/month (always-on with paid plan) |
| **Vercel** | Free | 100GB bandwidth, unlimited deployments |
| **OpenAI** | Pay-as-you-go | ~$0.002 per 1K tokens (GPT-3.5) |

### Estimated Monthly Cost

- **Infrastructure**: $0 (using free tiers)
- **OpenAI API**: ~$10-50 (depends on usage)
- **Total**: ~$10-50/month for first 1000 users

### Scaling Plan

When free tiers are exceeded:
- **Database**: Supabase Pro ($25/month) → 8GB, 100GB bandwidth
- **Backend**: Render Starter ($7/month) → Always-on, more resources
- **Total**: ~$30-70/month for up to 10,000 users

---

## Security Checklist

- [ ] Change all default passwords
- [ ] Use strong SECRET_KEY
- [ ] Enable HTTPS only (Vercel/Render do this by default)
- [ ] Set proper CORS origins
- [ ] Enable rate limiting (add middleware)
- [ ] Regularly update dependencies
- [ ] Monitor API usage and costs
- [ ] Set up error tracking (Sentry)
- [ ] Backup database regularly

---

## Monitoring & Analytics

### Recommended Tools (Free Tiers)

1. **Sentry** - Error tracking
2. **LogRocket** - Session replay
3. **Google Analytics** - User analytics
4. **Uptime Robot** - Uptime monitoring

---

## Continuous Deployment

Both Vercel and Render automatically deploy when you push to main branch:

```bash
git add .
git commit -m "Update feature X"
git push origin main
# Auto-deploys to production
```

### Environment-Specific Branches

- `main` → Production
- `staging` → Staging environment (optional)
- `dev` → Development

---

## Backup Strategy

### Database Backups

Supabase automatically backs up your database daily. To manual backup:

```bash
# Export data
pg_dump [SUPABASE_CONNECTION_STRING] > backup.sql

# Restore
psql [SUPABASE_CONNECTION_STRING] < backup.sql
```

### Code Backups

- GitHub serves as primary backup
- Consider additional backup to GitLab or Bitbucket

---

## Support

For deployment issues:
- **Render**: https://render.com/docs
- **Vercel**: https://vercel.com/docs
- **Supabase**: https://supabase.com/docs

---

**Your SkillMap India application is now live! 🚀**
