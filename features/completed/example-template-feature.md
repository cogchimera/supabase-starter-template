# Feature: Example Template Feature

**Status:** Completed  
**TDD:** Required  
**Started:** 2024-01-01  
**Completed:** 2024-01-01

---

**Note:** This is an example of what a completed feature file looks like. When you complete your first real feature, the AI will generate a file similar to this in `features/completed/`.

See `features/FEATURE_TEMPLATE.md` for the blank template.

---

## Requirements

- Users can view example data
- Data is protected by Row Level Security (RLS)
- Only authenticated users can access their own records

## Access Control

**Who can access:**
- Authenticated users only

**Permissions:**
- Users can SELECT, INSERT, UPDATE their own records (WHERE user_id = auth.uid())
- No DELETE permission (records are permanent)

**Authentication:**
- Session-based via Supabase Auth

## Data Model

**Tables involved:**
- `example_users` (created)

**Fields:**
- `id` (uuid, PRIMARY KEY, references auth.users)
- `email` (text, NOT NULL)
- `name` (text, nullable)
- `created_at` (timestamptz, auto-set)
- `updated_at` (timestamptz, auto-updated via trigger)

**Relationships:**
- `id` → `auth.users(id)` ON DELETE CASCADE

## UI/UX

**What users see:**
- Status indicator showing Supabase connection
- Welcome message

**What users can do:**
- View connection status
- (In your app: interact with data once authenticated)

**Success state:**
- Green "Connected" status

**Error state:**
- Red error message with details

## Edge Cases Considered

1. **Supabase not running**
   - Error message shown
   - Clear instructions in console

2. **Invalid credentials**
   - Connection fails gracefully
   - User sees helpful error

3. **Network timeout**
   - Query has timeout limit
   - Error handled appropriately

## Test Scenarios

### Happy Path
1. ✅ User connects to running Supabase → Connection succeeds
2. ✅ Authenticated user queries their data → Data returned
3. ✅ User inserts new record → Record created

### Edge Cases
1. ✅ Connection to offline Supabase → Clear error shown
2. ✅ Query with invalid credentials → Auth error shown
3. ✅ User queries empty table → Empty array returned (not error)

### Error Cases
1. ✅ User tries to access another user's data → RLS blocks (returns empty)
2. ✅ User tries to INSERT without auth → Permission denied
3. ✅ Malformed query → Error caught and logged

## Implementation Notes

**Decisions made:**
- Used `auth.users(id)` as primary key for automatic cascade delete
- Added `updated_at` trigger to automatically update timestamp
- RLS policies are strict: users can only access own data
- Error handling logs to console for debugging

**Patterns followed:**
- Standard table structure from `docs/ARCHITECTURE.md`
- RLS policy naming: "{Action} for {role}"
- Trigger function: `handle_updated_at()` reusable pattern

**Files created:**
- Migration: `supabase/migrations/20240101000000_example_users.sql`
- Tests: `tests/test_example.py`
- Frontend: `public/js/app.js` (connection test)

## Manual Testing Checklist

**Desktop:**
- [x] Chrome: Page loads, connection status shows
- [x] Firefox: Page loads correctly
- [x] Safari: Page loads correctly

**Mobile:**
- [x] iOS Safari: Page responsive, connection works
- [x] Android Chrome: Page responsive

**Edge Cases:**
- [x] Stop Supabase, reload page → Error shown clearly
- [x] Invalid credentials → Error message helpful
- [x] Browser console shows no unexpected errors

**Security:**
- [x] RLS policies prevent unauthorized access
- [x] Auth required for data access
- [x] No sensitive data in console logs

## Test Results

```bash
$ pytest tests/test_example.py -v

tests/test_example.py::test_supabase_connection PASSED
tests/test_example.py::test_example_table_exists PASSED
tests/test_example.py::test_example_rls_policy_authenticated_users PASSED
tests/test_example.py::test_example_rls_policy_blocks_other_users PASSED

4 passed in 2.34s
```

## Deployment

**Database:**
- [x] Migration applied to production via `supabase db push`
- [x] Verified in Supabase Studio

**Frontend:**
- [x] Deployed to Cloudflare Pages
- [x] Environment variables set
- [x] Production URL: https://your-project.pages.dev

## Completed

**Date:** 2024-01-01  
**Tests:** 4/4 passing  
**Deployed:** Yes  
**Notes:** Template example - serves as reference for future features

---

**This format captures:**
- What was built
- Why decisions were made
- How it was tested
- What was deployed

Use this as a reference when the AI generates completed feature files for your real features.
