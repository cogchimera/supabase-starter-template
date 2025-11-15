# Supabase TDD AI Starter - Template Guide

**DELETE THIS FILE after you've customized your project.**

---

## What Is This Template?

This is an opinionated starter template for building production-ready applications with AI pair programming (Claude, GPT, Cursor, etc.) that won't turn into unmaintainable technical debt.

### The Problem It Solves

Most AI-generated codebases become unmaintainable within a few months:
- Tests are missing or inadequate
- Security holes from unchecked AI assumptions
- Complexity creeps in (unnecessary dependencies, over-engineered solutions)
- No clear pattern for human/AI collaboration
- Code works initially but becomes fragile over time

### How This Template Solves It

**1. Enforced TDD Workflow**
- Tests written BEFORE implementation
- AI can't hide complexity in untested code
- Tests serve as specifications for AI

**2. Minimal Dependencies**
- Vanilla JavaScript (no framework lock-in)
- Direct Supabase usage (no ORMs)
- Python for testing (no npm bloat)
- Easy to understand, hard to over-engineer

**3. Clear Human/AI Boundaries**
- You: Architecture, security review, test design, decisions
- AI: Implementation, test writing, documentation
- Explicit workflow prevents AI from making architectural decisions

**4. Production-Ready Patterns**
- Row Level Security (RLS) from day one
- Proper database migrations
- Authentication built-in
- CI/CD ready

**5. Maintainable Over Time**
- Documentation captures "why" not just "what"
- Feature files track decisions and testing
- Code can evolve across releases without rewrites

---

## Tech Stack Decisions

### Why Supabase?
- ✅ Postgres with built-in auth, storage, real-time
- ✅ RLS forces security thinking upfront
- ✅ Edge Functions for serverless backend
- ✅ Great local development (Supabase CLI)
- ✅ No vendor lock-in (it's Postgres + open tools)

### Why Vanilla JavaScript?
- ✅ No framework churn (React/Vue/Svelte constantly evolving)
- ✅ AI can't hide complexity in framework magic
- ✅ Easier to audit what AI generates
- ✅ Smaller bundle size, faster load times
- ✅ Components still possible (Web Components or simple modules)

### Why Python for Testing?
- ✅ Pytest + Playwright = integration & E2E in one stack
- ✅ No npm/node_modules complexity
- ✅ Tests actual Supabase behavior (not mocked)
- ✅ Single language for all test automation
- ✅ Better for backend/database testing

### Why TDD (Selectively)?
- ✅ Tests become AI specifications (clearer than prose)
- ✅ Forces edge case thinking upfront
- ✅ Prevents "I didn't think of that" bugs
- ⚠️ Only enforced for: security, business logic, data integrity
- ❌ Skipped for: UI, simple CRUD, styling

---

## How to Use This Template

### Step 1: Fork and Clone

```bash
# Fork this repo on GitHub, then:
git clone https://github.com/YOUR_USERNAME/your-project-name.git
cd your-project-name
```

### Step 2: Set Up Supabase Locally

```bash
# Install Supabase CLI
brew install supabase/tap/supabase  # macOS
# or: scoop install supabase          # Windows
# or: npm install -g supabase         # Cross-platform

# Initialize Supabase in your project
supabase init

# Start local Supabase (Docker required)
supabase start

# Note the output - you'll need:
# - API URL (usually http://localhost:54321)
# - anon key
# - service_role key
```

### Step 3: Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your Supabase credentials from Step 2
# Your editor: nano .env  or  code .env
```

### Step 4: Run Example Migration

```bash
# This creates example tables and RLS policies
supabase db reset

# View your database in Supabase Studio
supabase studio
# Opens http://localhost:54323
```

### Step 5: Set Up Python Testing

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 6: Verify Setup

```bash
# Test database connection
python scripts/test_connection.py

# Run example tests
pytest tests/

# All tests should pass (they test the example schema)
```

### Step 7: Start Local Development

```bash
# Simple static file server
python -m http.server 8000 --directory public

# Visit: http://localhost:8000
# You should see the example app with Supabase auth working
```

---

## Customizing for Your Project

### Your First Task: Use AI to Customize the Template

The first item in `BACKLOG.md` is:

```markdown
## 🎯 Getting Started (Do This First!)
- [ ] Customize README.md with your project details
- [ ] Replace example features in BACKLOG.md with your features
- [ ] Review docs/ARCHITECTURE.md and add your design decisions
- [ ] Delete TEMPLATE_README.md (this file)
```

**This teaches you the workflow with low-stakes changes.**

### Files You MUST Customize

1. **README.md**
   - Replace title with your project name
   - Update description with what your app does
   - Keep the Quick Start section (it's generic)
   - Update the deployment section if needed

2. **BACKLOG.md**
   - Delete the example features
   - Add your features in priority order
   - Keep the format (see examples in the file)

3. **supabase/migrations/**
   - Delete `20240101000000_example_users.sql`
   - Create your first migration: `supabase migration new create_your_tables`
   - Define your schema with RLS policies

4. **docs/ARCHITECTURE.md**
   - Document your design decisions
   - Add your schema diagrams
   - Document your RLS patterns
   - Keep the examples for reference

5. **public/**
   - Replace `index.html` with your app
   - Build your UI in `js/` and `css/`
   - Keep the Supabase client initialization pattern

6. **tests/**
   - Delete example tests
   - Write tests for YOUR features (see TDD workflow)

### Files You Should KEEP (Don't Modify)

- ✅ `docs/AI_INSTRUCTIONS.md` - The AI pair programming guide
- ✅ `docs/DEVELOPMENT_WORKFLOW.md` - The feature development process
- ✅ `.gitignore` - Standard ignores
- ✅ `requirements.txt` - May need to add deps, but don't remove existing
- ✅ `scripts/test_connection.py` - Useful for debugging
- ✅ `.github/workflows/test.yml` - CI/CD pipeline

---

## Working with AI: The Core Workflow

### The Human/AI Contract

**You (Human) are responsible for:**
- Deciding what to build (product decisions)
- Designing the architecture (database schema, API structure)
- Reviewing security (RLS policies, auth flows)
- Testing manually (does it actually work?)
- Making tradeoff decisions (performance vs simplicity, etc.)

**AI is responsible for:**
- Writing tests based on your requirements
- Implementing features to pass tests
- Refactoring code while keeping tests green
- Generating documentation
- Suggesting edge cases you might have missed

### The Feature Development Loop

**Detailed instructions are in `docs/DEVELOPMENT_WORKFLOW.md`**

Quick version:

1. You pick a feature from `BACKLOG.md`
2. Say to AI: "Begin next feature"
3. AI asks clarifying questions (access control, data model, edge cases)
4. AI determines if TDD is required (security/business logic = yes)
5. AI writes test scenarios, you approve
6. AI implements tests (should fail)
7. AI implements feature (tests pass)
8. AI generates manual testing checklist
9. You test manually, report bugs
10. AI fixes bugs, you retest
11. You say "feature complete"
12. AI archives feature, updates BACKLOG.md

### When TDD Is Required

AI will automatically assess if TDD is needed. TDD is **mandatory** for:

- ✅ **Access control** - RLS policies, authentication, authorization
- ✅ **Business logic with edge cases** - Date calculations, event triggers, complex state
- ✅ **Data integrity** - Unique constraints, access code generation, migrations
- ✅ **Security-critical code** - Input validation, SQL injection prevention

TDD is **optional** for:

- ⚠️ API integrations (helpful but not required)
- ⚠️ Complex frontend state (if it emerges)

TDD is **skipped** for:

- ❌ UI components (manual visual testing is better)
- ❌ Simple CRUD operations (Supabase handles this well)
- ❌ Styling and layouts

---

## Project Structure Explained

```
your-project/
│
├── README.md                           # Your project documentation
├── TEMPLATE_README.md                  # This file (DELETE after setup)
├── BACKLOG.md                          # Prioritized feature list
├── .env.example                        # Config template
├── .env                                # Your local config (gitignored)
├── .gitignore                          # Standard ignores
├── requirements.txt                    # Python test dependencies
│
├── docs/                               # Reference documentation
│   ├── ARCHITECTURE.md                 # Design decisions, patterns, schema
│   ├── AI_INSTRUCTIONS.md              # How to work with AI effectively
│   └── DEVELOPMENT_WORKFLOW.md         # Step-by-step feature process
│
├── features/                           # Feature tracking (AI maintains)
│   ├── in-progress/                    # Currently being developed
│   │   └── feature-name.md             # Requirements, tests, notes
│   └── completed/                      # Archived features
│       └── feature-name.md             # Documentation of what was built
│
├── supabase/                           # Supabase configuration
│   ├── config.toml                     # Supabase CLI config
│   ├── migrations/                     # Database schema versions
│   │   └── YYYYMMDDHHMMSS_description.sql
│   └── functions/                      # Edge Functions (serverless)
│       └── function-name/
│
├── tests/                              # All tests (Python)
│   ├── conftest.py                     # Pytest fixtures
│   ├── test_access_codes.py            # Example: data integrity
│   ├── test_rls_policies.py            # Example: security
│   ├── test_auth.py                    # Example: authentication
│   └── README.md                       # Testing guide
│
├── public/                             # Frontend (vanilla JS)
│   ├── index.html                      # Main entry point
│   ├── css/
│   │   └── main.css                    # Styles
│   └── js/
│       ├── components/                 # Reusable UI modules
│       ├── supabase-client.js          # Supabase initialization
│       └── app.js                      # Main application logic
│
├── scripts/                            # Utility scripts
│   ├── test_connection.py              # Verify Supabase connection
│   └── setup_local.sh                  # Automate local setup
│
└── .github/
    └── workflows/
        └── test.yml                    # CI/CD: run tests on push
```

---

## Example: From Template to Production App

This template was used to build **Gifto** (a gift list manager for parents):

**Timeline:** 3 days from template to private beta

**What was built:**
- Multi-role system (list admins, giftees, gifters)
- Access code authentication (no signup for giftees/gifters)
- Event-based reveal logic (hide purchases until after event)
- Image uploads to Supabase Storage
- Barcode scanning for product lookup
- QR code sharing
- PWA for mobile installation

**Key stats:**
- 47 tests written (all before implementation)
- 100% RLS policy coverage from day one
- Zero framework dependencies
- Zero security bugs found in beta
- Deployed to Cloudflare Pages + Supabase

**Lessons learned:**
- TDD for RLS policies caught 3 potential data leaks
- Feature files made it easy to remember why decisions were made
- AI generated good code when given clear test specifications
- Manual testing found UX issues automated tests missed
- Vanilla JS was fast to load and easy to debug

---

## Deployment

### Development Environment

You're running locally with:
- Supabase CLI (local Postgres, Auth, Storage)
- Python HTTP server for frontend
- Tests run against local Supabase

### Production Supabase Setup

```bash
# Create a project on supabase.com
# Then link your local project:
supabase link --project-ref your-project-ref

# Push your migrations to production:
supabase db push

# Deploy Edge Functions:
supabase functions deploy
```

### Frontend Hosting Options

**Cloudflare Pages (Recommended)**
```bash
# Install Wrangler
npm install -g wrangler

# Deploy
wrangler pages deploy public

# Set environment variables in Cloudflare dashboard:
# - PUBLIC_SUPABASE_URL
# - PUBLIC_SUPABASE_ANON_KEY
```

**Vercel**
```bash
npm install -g vercel
vercel deploy
# Point to /public directory
```

**Netlify**
```bash
npm install -g netlify-cli
netlify deploy --dir=public
```

### CI/CD with GitHub Actions

The included `.github/workflows/test.yml` will:
1. Run linting on every push
2. Run all tests
3. Block merges if tests fail
4. (Optionally) Auto-deploy to production on `main` branch

---

## FAQ

### Why not use a framework like React or Next.js?

Frameworks add complexity and change frequently. With AI code generation, you want:
- Simple code that's easy to audit
- Minimal dependencies to manage
- Code that won't be "outdated" in 2 years
- No framework-specific quirks AI might get wrong

Vanilla JS + Web Components give you structure without lock-in.

### Why Python for testing when the frontend is JavaScript?

1. Integration tests (Supabase, database) are easier in Python
2. Playwright (E2E testing) works great with Python
3. No npm/node_modules bloat in the repo
4. One test runner (pytest) for everything
5. Backend logic testing is more important than frontend unit tests

### Can I add TypeScript?

Yes, but it goes against the "minimal dependencies" principle. If you need it:
1. Add TypeScript to your build process
2. Update tests to handle TS compilation
3. Document your decision in `ARCHITECTURE.md`

### Can I add a framework later?

Yes. The backend (Supabase) is framework-agnostic. You can:
- Replace `public/` with a Next.js app
- Keep using the same Supabase backend
- Keep the same test infrastructure
- Keep the AI workflow

### What if I don't want to use AI pair programming?

The template still works without AI:
- Tests provide good documentation
- Structure enforces good practices
- Migrations are version-controlled
- RLS patterns prevent security issues

But you'll miss the productivity boost of AI implementation.

### How do I handle secrets?

- ✅ Use `.env` for local development (gitignored)
- ✅ Use Supabase environment variables for backend
- ✅ Use hosting provider's environment variables for frontend
- ❌ Never commit secrets to git
- ❌ Never put secrets in frontend code (use Edge Functions)

---

## Getting Help

### Read These First

1. **`docs/AI_INSTRUCTIONS.md`** - Complete AI pair programming guide
2. **`docs/DEVELOPMENT_WORKFLOW.md`** - Step-by-step feature process
3. **`docs/ARCHITECTURE.md`** - Pattern examples and decisions

### Common Issues

**"Supabase start fails"**
- Ensure Docker is running
- Check Docker has enough resources (4GB+ RAM)
- Try: `supabase stop` then `supabase start`

**"Tests failing"**
- Check `.env` has correct Supabase credentials
- Verify Supabase is running: `supabase status`
- Check migrations are applied: `supabase db reset`

**"AI generating bad code"**
- Review `docs/AI_INSTRUCTIONS.md` for prompting patterns
- Be more specific in test scenarios
- Break features into smaller pieces
- Review and reject bad implementations early

**"RLS policies not working"**
- Test with `supabase db reset` (reapplies policies)
- Check policy SQL in migrations
- Use Supabase Studio to test policies manually
- Add tests for each policy

---

## Next Steps

1. ✅ Complete the "Getting Started" section in `BACKLOG.md`
2. ✅ Read `docs/AI_INSTRUCTIONS.md` 
3. ✅ Read `docs/DEVELOPMENT_WORKFLOW.md`
4. ✅ Say to your AI: "Begin next feature"
5. ✅ Build your first real feature
6. ✅ Deploy to production
7. ✅ Delete this file (`TEMPLATE_README.md`)

---

## License

MIT - Fork, customize, ship, share improvements.

---

**You're ready. Start building.** 🚀
