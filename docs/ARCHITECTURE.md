# Architecture

**Document your design decisions here as you build.**

---

## Tech Stack

- **Backend:** Supabase (Postgres, Auth, Storage, Edge Functions)
- **Frontend:** Vanilla JavaScript (no framework)
- **Testing:** Python (pytest + Playwright)
- **Hosting:** Static host (Vercel/Netlify/Cloudflare Pages)

---

## Database Patterns

### Table Naming
- Use `snake_case`
- Singular nouns (e.g., `user`, `item`, not `users`, `items`)

### Standard Fields
```sql
id uuid PRIMARY KEY DEFAULT gen_random_uuid()
created_at timestamptz DEFAULT now()
updated_at timestamptz DEFAULT now()
```

### Foreign Keys
```sql
user_id uuid REFERENCES auth.users(id) ON DELETE CASCADE
```

---

## RLS Policy Patterns

### Pattern: User Owns Resource
```sql
CREATE POLICY "Users can manage own items"
ON item FOR ALL
TO authenticated
USING (user_id = auth.uid())
WITH CHECK (user_id = auth.uid());
```

### Pattern: Public Read, Authenticated Write
```sql
CREATE POLICY "Anyone can read"
ON item FOR SELECT
TO public
USING (true);

CREATE POLICY "Authenticated can write"
ON item FOR INSERT
TO authenticated
WITH CHECK (user_id = auth.uid());
```

---

## Frontend Patterns

### File Organization
```
public/js/
├── components/       # Reusable UI modules
├── supabase-client.js
└── app.js
```

### Supabase Client
```javascript
const supabase = window.supabase.createClient(
  SUPABASE_URL,
  SUPABASE_ANON_KEY
);
```

### Error Handling
```javascript
const { data, error } = await supabase
  .from('item')
  .select();

if (error) {
  console.error('Error:', error.message);
  return;
}
```

---

## Testing Patterns

### Test File Naming
- `tests/test_{feature}.py`
- One test file per feature/module

### Pytest Fixtures
Use `conftest.py` for shared setup (Supabase client, test data)

### What to Test
- ✅ RLS policies (security-critical)
- ✅ Business logic (edge cases)
- ✅ Data integrity (validation, constraints)
- ❌ UI (manual testing)
- ❌ Simple CRUD (Supabase handles)

---

## Design Decisions

*Add your decisions here as you make them:*

**Example:**
- **Decision:** Use access codes instead of signup for guests
- **Rationale:** Lower friction, better for sharing
- **Tradeoffs:** Can't email users directly, harder to track individuals
