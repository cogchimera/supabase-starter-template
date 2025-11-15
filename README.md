# Your Project Name

> Replace this with your project description

**Built with:** Supabase + Vanilla JS + AI Pair Programming

---

## 🚀 Getting Started

**New to this template?** → [GETTING_STARTED.md](GETTING_STARTED.md)

**Building features?** → [docs/FEATURE_WORKFLOW.md](docs/FEATURE_WORKFLOW.md)

**Working with AI?** → [docs/AI_PAIRING_GUIDE.md](docs/AI_PAIRING_GUIDE.md)

**Deploying to production?** → [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

**Building a mobile app?** → [docs/MOBILE_DEPLOYMENT.md](docs/MOBILE_DEPLOYMENT.md)

**Advanced patterns?** → [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---

## 📋 Quick Commands

```bash
# Start local Supabase
supabase start

# Run tests
pytest tests/

# Start dev server
python -m http.server 8000 --directory public

# Deploy migrations
supabase db push
```

---

## 📁 Project Structure

```
├── features/BACKLOG.md         # Your feature roadmap
├── docs/                       # How to build with AI
├── supabase/migrations/        # Database schema
├── tests/                      # Python tests (pytest)
└── public/                     # Frontend (vanilla JS)
```

---

## 🚢 Deployment

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for complete deployment instructions including:
- Multi-environment setup (DEV/TEST/PROD)
- Supabase production configuration
- Cloudflare Pages deployment
- Continuous deployment workflows

See [docs/MOBILE_DEPLOYMENT.md](docs/MOBILE_DEPLOYMENT.md) for mobile app deployment to iOS and Android.

---

## 🎯 Advanced Patterns

This template includes production-ready patterns for:

**Authentication & Access:**
- Passwordless/link-based authentication
- Anonymous user tracking
- Waitlist/approval workflows

**Integrations:**
- External API abstraction (swappable providers)
- Transactional email (Edge Functions + Resend/SendGrid)
- Image handling (local uploads + remote URLs)

**Infrastructure:**
- Multi-environment deployments
- Mobile app support (Capacitor)
- Environment-specific configuration

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for implementation details.

---

**License:** MIT
