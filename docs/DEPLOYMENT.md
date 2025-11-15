# Deployment Guide

**Complete guide for deploying to production (Supabase + Cloudflare Pages)**

---

## Overview

This template uses:
- **Supabase** for backend (database, auth, storage, edge functions)
- **Cloudflare Pages** for frontend hosting (static files)

You'll need two Supabase projects:
- **Development** - for local testing (`supabase start`)
- **Production** - hosted on supabase.com

---

## Part 1: Supabase Production Setup

### Step 1: Create Supabase Account

1. Go to [supabase.com](https://supabase.com)
2. Sign up (free tier is fine for development)
3. Verify email

### Step 2: Create Production Project

1. Click "New Project"
2. Choose organization (or create one)
3. Project settings:
   - **Name:** `your-project-name-prod`
   - **Database Password:** Generate strong password (save it!)
   - **Region:** Choose closest to your users
   - **Pricing Plan:** Free (upgrade later if needed)
4. Click "Create new project"
5. Wait 2-3 minutes for setup

### Step 3: Get Production Credentials

From your project dashboard:

1. Click "Settings" (gear icon)
2. Go to "API" section
3. Copy these values:
   - **Project URL** (looks like: `https://xxx.supabase.co`)
   - **anon public** key
   - **service_role** key (secret, never commit!)

Save these for later.

### Step 4: Link Local Project to Production

```bash
# In your project directory
supabase link --project-ref your-project-ref

# Find your project ref in Supabase dashboard:
# Settings > General > Reference ID
```

### Step 5: Push Database Migrations

```bash
# Apply all migrations to production
supabase db push

# Verify in Supabase Studio (web interface)
# Your tables and RLS policies should now exist in production
```

### Step 6: Deploy Edge Functions (if you have any)

```bash
# Deploy all functions
supabase functions deploy

# Or deploy specific function:
# supabase functions deploy function-name
```

---

## Part 2: Cloudflare Pages Setup

### Step 1: Create Cloudflare Account

1. Go to [cloudflare.com](https://www.cloudflare.com)
2. Sign up (free plan is fine)
3. Verify email

### Step 2: Connect GitHub Repository

1. Go to "Workers & Pages" from dashboard
2. Click "Create application" → "Pages"
3. Click "Connect to Git"
4. Select your GitHub repository
5. Authorize Cloudflare

### Step 3: Configure Build Settings

**For this template:**
- **Framework preset:** None
- **Build command:** (leave empty)
- **Build output directory:** `public`
- **Root directory:** (leave empty)

Click "Save and Deploy"

### Step 4: Add Environment Variables

After first deployment:

1. Go to your Pages project
2. Click "Settings" → "Environment variables"
3. Add these variables for **Production**:

```
PUBLIC_SUPABASE_URL = https://xxx.supabase.co
PUBLIC_SUPABASE_ANON_KEY = your-anon-key-here
```

**Important:** Prefix with `PUBLIC_` so they're exposed to frontend.

4. Click "Save"
5. Redeploy: "Deployments" → "···" → "Retry deployment"

### Step 5: Get Your Production URL

Your site will be at: `https://your-project.pages.dev`

You can add a custom domain later in Settings.

---

## Part 3: Verify Deployment

### Check Frontend

1. Visit your Cloudflare Pages URL
2. Open browser DevTools (F12)
3. Console should show no errors
4. Test Supabase connection (if you have auth UI)

### Check Database

1. Go to Supabase dashboard
2. Open "Table Editor"
3. Verify tables exist
4. Test RLS policies (try unauthorized access)

### Check Edge Functions

```bash
# Test function endpoint
curl https://xxx.supabase.co/functions/v1/your-function

# Should return expected response
```

---

## Part 4: Environment Summary

### Development (Local)

```bash
# Start local Supabase
supabase start

# Start dev server
python -m http.server 8000 --directory public

# URLs:
# Frontend: http://localhost:8000
# Supabase Studio: http://localhost:54323
# Supabase API: http://localhost:54321
```

**Environment variables (.env):**
```
SUPABASE_URL=http://localhost:54321
SUPABASE_ANON_KEY=eyJ... (from supabase start output)
```

### Production

**Frontend:** `https://your-project.pages.dev`  
**Supabase:** `https://xxx.supabase.co`

**Environment variables (Cloudflare Pages):**
```
PUBLIC_SUPABASE_URL=https://xxx.supabase.co
PUBLIC_SUPABASE_ANON_KEY=eyJ...
```

---

## Part 5: Continuous Deployment

### Auto-Deploy on Push

Cloudflare Pages automatically deploys when you push to GitHub:

**Production branch:** `main`  
**Preview branches:** All other branches get preview deployments

To change which branch deploys to production:
1. Cloudflare Pages → Settings → Builds & deployments
2. Change "Production branch"

### Deploy Supabase Changes

**Migrations:**
```bash
# Create new migration
supabase migration new your_change_description

# Edit the SQL file in supabase/migrations/

# Test locally
supabase db reset

# Push to production
supabase db push
```

**Edge Functions:**
```bash
# After changing function code
supabase functions deploy function-name
```

---

## Part 6: Deployment Checklist

Before deploying to production:

**Code:**
- [ ] All tests passing (`pytest tests/`)
- [ ] No console errors in browser
- [ ] RLS policies tested manually
- [ ] Environment variables set correctly

**Supabase:**
- [ ] Migrations applied (`supabase db push`)
- [ ] Edge functions deployed
- [ ] Database backups enabled (Settings → Database → Backups)
- [ ] RLS enabled on all tables

**Cloudflare:**
- [ ] Environment variables set
- [ ] Custom domain configured (if needed)
- [ ] SSL certificate active (automatic)

**Security:**
- [ ] No secrets in frontend code
- [ ] service_role key never exposed
- [ ] CORS configured if needed

---

## Part 7: Rollback Procedure

### Rollback Frontend

**Cloudflare Pages:**
1. Go to "Deployments"
2. Find last working deployment
3. Click "···" → "Rollback to this deployment"

### Rollback Database

**Supabase:**
```bash
# List migrations
supabase migration list

# Revert last migration (be careful!)
# You'll need to write a down migration
```

**Better approach:** Use database backups
1. Supabase dashboard → Settings → Database → Backups
2. Restore from backup point

---

## Part 8: Monitoring

### Supabase Monitoring

Dashboard shows:
- Database size
- API requests
- Active connections
- Error logs

**Logs:** Settings → Logs (Postgres, API, Auth, Storage)

### Cloudflare Monitoring

Dashboard shows:
- Requests
- Bandwidth
- Deployment history
- Build logs

---

## Part 9: Costs

### Supabase Free Tier

- 500MB database
- 1GB file storage
- 2GB bandwidth
- 50,000 monthly active users

**Limits:** [supabase.com/pricing](https://supabase.com/pricing)

### Cloudflare Pages Free Tier

- Unlimited sites
- Unlimited requests
- Unlimited bandwidth
- 500 builds/month

**Limits:** [developers.cloudflare.com/pages/platform/limits](https://developers.cloudflare.com/pages/platform/limits)

---

## Part 10: Troubleshooting

### "Can't connect to Supabase from frontend"

**Check:**
- Environment variables set in Cloudflare
- Variables prefixed with `PUBLIC_`
- Redeployed after adding variables
- No typos in Supabase URL

### "RLS policy blocking legitimate access"

**Check:**
- Policy uses `auth.uid()` correctly
- User is authenticated (check session)
- Policy matches your use case (INSERT vs SELECT vs UPDATE)
- Test policy in Supabase Studio SQL editor

### "Migration failed to apply"

**Check:**
- SQL syntax errors
- Dependency on tables that don't exist yet
- Conflicts with existing schema
- Run `supabase db reset` locally first

### "Edge function not working"

**Check:**
- Function deployed: `supabase functions list`
- Logs: `supabase functions logs function-name`
- Environment variables set in Supabase dashboard
- CORS headers if calling from frontend

---

## Part 11: Alternative Hosting Options

### Instead of Cloudflare Pages

**Vercel:**
```bash
npm install -g vercel
vercel deploy --prod
```

**Netlify:**
```bash
npm install -g netlify-cli
netlify deploy --prod --dir=public
```

**Pros/Cons:**
- Vercel: Great DX, more expensive at scale
- Netlify: Good free tier, slower builds
- Cloudflare: Best performance, global CDN

All work the same way - point to `public/` directory.

---

## Part 12: Multiple Environment Strategy

### Overview
Many projects need separate environments for development, testing, and production.

**Recommended setup:**
- **DEV:** Active development, deploys from `dev` branch
- **TEST/STAGING:** Beta testing, deploys from `main` branch
- **PROD:** Production, deploys from `prod` branch or via manual trigger

### Supabase Projects
Create separate Supabase projects:
1. `your-project-dev` - Development database
2. `your-project-test` - Staging/beta database
3. `your-project-prod` - Production database

**Why separate projects?**
- Prevents accidental production data corruption
- Safe testing of migrations
- Different API keys per environment

### Setup Steps

#### 1. Create Projects
For each environment, repeat:
1. Create Supabase project on supabase.com
2. Save credentials (URL, anon key, service key)
3. Link locally: `supabase link --project-ref xxx`

#### 2. Environment Variables

**Local (.env.dev, .env.test):**
```bash
# .env.dev
SUPABASE_URL=https://xxx-dev.supabase.co
SUPABASE_ANON_KEY=dev-anon-key
SUPABASE_SERVICE_ROLE_KEY=dev-service-key

# .env.test
SUPABASE_URL=https://xxx-test.supabase.co
SUPABASE_ANON_KEY=test-anon-key
SUPABASE_SERVICE_ROLE_KEY=test-service-key
```

**Cloudflare Pages:**
- Production environment variables (from .env.prod)
- Preview environment variables (from .env.test)

#### 3. Branch-Based Deployment

**GitHub Actions workflow update:**
```yaml
# Deploy to different Cloudflare environments based on branch
- name: Deploy to Cloudflare
  run: |
    if [ "${{ github.ref }}" == "refs/heads/prod" ]; then
      echo "Deploying to production"
      # Deploy to production
    elif [ "${{ github.ref }}" == "refs/heads/main" ]; then
      echo "Deploying to test"
      # Deploy to test/staging
    fi
```

#### 4. Migration Strategy

**Workflow:**
```bash
# Test migration locally (DEV database)
supabase db reset

# Push to DEV
supabase link --project-ref dev-project
supabase db push

# After testing, push to TEST
supabase link --project-ref test-project
supabase db push

# After validation, push to PROD
supabase link --project-ref prod-project
supabase db push
```

**Pro tip:** Keep migrations in sync by testing in DEV first, always.

---

## Questions?

**Supabase docs:** [supabase.com/docs](https://supabase.com/docs)
**Cloudflare docs:** [developers.cloudflare.com/pages](https://developers.cloudflare.com/pages)

**Common issues:** Check GitHub Issues in this template repo.
