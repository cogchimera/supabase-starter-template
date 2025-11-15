# Feature Backlog

**Priority order:** Top to bottom. Work on one at a time.

---

## 🎯 Getting Started (Do These First!)

### Setup: Get Local & Deployed Dev Running

**Goal:** Verify template works end-to-end before building features.

**Requirements:**
- Local Supabase running
- Dev environment deployed to Cloudflare Pages
- Can view default index.html in both environments
- Tests pass

**Steps:**
1. Follow GETTING_STARTED.md to set up local Supabase
2. Follow docs/DEPLOYMENT.md to deploy to Cloudflare + Supabase production
3. Run `pytest tests/` locally (should pass example tests)
4. Open `http://localhost:8000` - verify default page loads
5. Open your deployed URL - verify default page loads
6. Update project title in `public/index.html`
7. Test both environments show new title

**Then:**
- [ ] **Customize README.md** - Replace project name and description
- [ ] **Update this BACKLOG.md** - Replace example features with your real features
- [ ] **Review docs/ARCHITECTURE.md** - Add your design decisions
- [ ] **Delete GETTING_STARTED.md** - Once you're done with setup

---

## 📋 Example Features (Replace These)

- [ ] User authentication (email + password)
- [ ] User profile management
- [ ] Create/read/update/delete main entity
- [ ] Share entity with other users
- [ ] Upload images for entities
- [ ] Email notifications

---

## 🔧 Technical Debt

*Add items here when you discover them*

---

## ✅ Completed

*Completed features move here automatically*
