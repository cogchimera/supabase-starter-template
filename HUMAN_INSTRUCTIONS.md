# Human Instructions

**Your guide to building features with AI pair programming.**

Cross-reference: [AI_INSTRUCTIONS.md](AI_INSTRUCTIONS.md) documents what the AI is doing during this process.

---

## Your Role

You are the **architect** and **product owner**:
- Make design decisions (database schema, API structure)
- Prioritize features (add, remove, reorder backlog)
- Review security (RLS policies, authentication)
- Test manually (does it actually work?)
- Approve completion (when to ship)

The AI is your **implementation partner**:
- Writes tests based on your requirements
- Implements code to pass those tests
- Generates documentation
- Suggests edge cases you might miss

---

## You Control Everything

This template adapts to YOU:

✅ **Edit `features/BACKLOG.md`** - Add, remove, reorder features anytime  
✅ **Modify `AI_INSTRUCTIONS.md`** - Change how AI behaves  
✅ **Update `docs/ARCHITECTURE.md`** - Document your decisions  
✅ **Change `HUMAN_INSTRUCTIONS.md`** (this file!) - Adjust the workflow

You are in control. The AI follows your lead.

---

## The Development Loop

### Starting a Feature

**Step 1: Prepare the Backlog**

Open `features/BACKLOG.md`. Before saying "begin next feature":
- Ensure top item is clear and ready
- Add/remove/reorder features as needed
- This is YOUR product roadmap

**Step 2: Start Development**

Say to AI: **"begin next feature"**

The AI will:
- Read the top item from backlog
- Assess if TDD (Test-Driven Development) is required
- Tell you: "TDD is [REQUIRED/OPTIONAL/NOT REQUIRED] because..."

**Step 3: Answer AI's Questions**

AI asks clarifying questions about:
- **Access control:** Who can perform this action? What permissions?
- **Data model:** What tables/fields are involved? What gets created/updated?
- **UI/UX:** What should users see and do?
- **Edge cases:** What unusual situations might occur?

Answer honestly. Say **"decide later"** if unsure - the AI will document it and you can revisit.

**Step 4: Review Test Scenarios**

If TDD is required/optional, AI proposes test scenarios:
- **Happy path** - Normal usage (2-3 scenarios)
- **Edge cases** - Boundaries, unusual inputs (2-3 scenarios)
- **Error cases** - Failures, validation (2-3 scenarios)
- **Alternative paths** - Different user flows (1-2 scenarios)

Your job:
- Check if important scenarios are covered
- Add any missing scenarios ("What about X?")
- Approve or request changes

---

### Implementation Phase

**Step 5: AI Writes Tests**

AI creates tests in `tests/test_{feature}.py`

These tests will FAIL initially (no implementation exists yet). This is normal and expected.

AI tells you: **"Tests written and failing. Ready to implement."**

**Step 6: You Approve Implementation**

Review test scenarios one last time, then say: **"proceed with implementation"**

AI writes code to pass tests using:
- Vanilla JavaScript (frontend)
- Supabase (backend - RLS, Auth, Storage)
- Simple, readable code (no clever tricks)

**Step 7: AI Reports Results**

AI runs: `pytest tests/`

If tests fail, AI fixes them and re-runs until all pass.

AI tells you: **"All tests passing ✓"**

---

### Testing Phase (Your Job!)

**Step 8: Manual Testing**

AI generates a checklist specific to this feature. Example:

```
MANUAL TESTING:
- [ ] Test on Chrome desktop
- [ ] Test on mobile Safari  
- [ ] Try invalid access code
- [ ] Upload image larger than 5MB (should reject)
- [ ] Check browser console for errors
```

**Do each item thoroughly.** Test on real devices when possible.

**Step 9: Report Bugs Clearly**

If you find issues, report them like this:

```
Bug: Save button doesn't work on iPhone Safari
Steps: Open app on iPhone, click save button
Expected: Item should be saved
Actual: Nothing happens, no error shown
```

AI will:
- Ask for any missing details
- Add a test for the bug (if appropriate)
- Fix the code
- Re-run tests
- Ask you to verify the fix

**Step 10: Complete the Feature**

When satisfied with testing, say: **"feature complete"**

AI will:
- Move `features/in-progress/{feature}.md` → `features/completed/`
- Remove completed item from `features/BACKLOG.md`
- Show you the next feature in the backlog

---

## When TDD is Required

AI enforces TDD (tests before code) for:

✅ **Access control** - RLS policies, authentication checks, authorization  
✅ **Business logic with edge cases** - Date calculations, event triggers, complex state transitions  
✅ **Data integrity** - Validation rules, unique constraints, access code generation  
✅ **Security-critical code** - Input sanitization, SQL injection prevention

**Why mandatory?** These areas are too important to leave untested. Tests become the specification - AI implements exactly what tests define, catching security holes and edge cases early.

## When TDD is Optional

⚠️ **API integrations** - Helps catch API changes, but not critical  
⚠️ **Complex frontend state** - If it gets complicated, tests help

**Why optional?** Helpful but not security-critical. You decide based on complexity.

## When TDD is Skipped

❌ **UI components** - Visual testing works better  
❌ **Simple CRUD** - Supabase handles this well  
❌ **Styling and layouts** - Tests would be overhead

**Why skip?** Manual testing is faster and more effective for these areas.

---

## Review Checklist

Before approving AI's implementation, check:

**Security:**
- [ ] RLS policies prevent unauthorized access
- [ ] Input validation is present (size, format, type)
- [ ] No SQL injection vectors
- [ ] Authentication required where needed
- [ ] Sensitive data not exposed in frontend

**Architecture:**
- [ ] Follows existing patterns in `docs/ARCHITECTURE.md`
- [ ] No new dependencies added without discussion
- [ ] Code is in the right location
- [ ] Database migration is reversible
- [ ] Naming conventions followed

**Quality:**
- [ ] All automated tests pass
- [ ] Manual testing complete (checklist done)
- [ ] No console errors in browser
- [ ] Works on mobile devices
- [ ] Performance is acceptable

---

## Common Prompts

**Starting a feature:**
```
begin next feature
```

**After reviewing test scenarios:**
```
Looks good, proceed with implementation
```

or
```
Add test scenario: what if user is offline?
```

**During implementation:**
```
Can you explain why you chose this approach?
```

**Bug reporting:**
```
Bug: The upload button is disabled after first use
Steps: Upload image, try to upload again
Expected: Should be able to upload multiple times
Actual: Button stays disabled after first upload
```

**Completion:**
```
feature complete
```

**Requesting changes to AI behavior:**
```
Update AI_INSTRUCTIONS.md to always include error logging in catch blocks
```

---

## Tips for Success

### Be Specific in Requirements

❌ **Too vague:** "Add user profiles"

✅ **Better:** "Users can upload a profile photo (max 2MB, jpg/png only), change their display name (3-50 characters), and add optional bio text (max 500 characters). Photos stored in Supabase Storage bucket 'avatars'."

### Review Test Scenarios Carefully

This is your chance to think through edge cases. AI will implement exactly what tests define.

- Missing test = missing behavior
- Wrong test = wrong implementation
- Clear tests = clear code

### Test on Actual Devices

Automated tests catch logic errors. Manual testing catches:
- UX issues (confusing flows, poor error messages)
- Browser-specific bugs (Safari vs Chrome)
- Mobile-specific problems (touch targets too small)
- Performance issues (slow on 3G)

### Report Bugs Clearly

Include:
- What you did (exact steps)
- What happened (actual behavior)
- What you expected (desired behavior)
- Error messages (if any)
- Device/browser (if relevant)

### Don't Over-Engineer

If AI proposes a complex solution, push back:

```
This seems too complex. Can we solve this with:
- Plain SQL instead of a helper function?
- Vanilla JS instead of a library?
- Direct API call instead of abstraction?
```

Simple code is maintainable code.

---

## What AI is Doing (from AI_INSTRUCTIONS.md)

When you say "begin next feature", the AI:

1. Reads `features/BACKLOG.md` (top item)
2. Checks files for context:
   - `HUMAN_INSTRUCTIONS.md` (what you expect)
   - `docs/ARCHITECTURE.md` (design patterns)
   - `docs/AI_PAIRING_GUIDE.md` (examples and philosophy)
   - `features/in-progress/*.md` (current feature context)
   - `features/completed/*.md` (recent 3-5 features for patterns)
   - `README.md` (project overview)
3. Assesses TDD requirement
4. Creates `features/in-progress/{feature-name}.md`
5. Asks clarifying questions
6. Proposes test scenarios
7. Writes tests (should fail initially)
8. After your approval, implements feature
9. Runs tests (fixes until all pass)
10. Generates manual testing checklist
11. Waits for your feedback

---

## File Structure Quick Reference

```
├── features/BACKLOG.md              # YOUR feature roadmap
├── features/in-progress/            # Active feature docs
├── features/completed/              # Archive of past features
├── tests/                           # All automated tests
├── docs/ARCHITECTURE.md             # Design patterns
├── AI_INSTRUCTIONS.md               # AI behavior rules
└── HUMAN_INSTRUCTIONS.md            # This file
```

---

## Getting Help

**If AI generates bad code:**
- Be more specific in test scenarios
- Break feature into smaller pieces
- Ask: "Can you simplify this?"
- Check `docs/AI_PAIRING_GUIDE.md` for prompting examples

**If tests fail unexpectedly:**
- Check `.env` has correct Supabase credentials
- Verify Supabase is running: `supabase status`
- Reset database: `supabase db reset`
- Check migration files for syntax errors

**If you need to change AI behavior:**
- Edit `AI_INSTRUCTIONS.md` directly
- Add/modify rules in the "Key Rules" section
- AI reads this file before each feature

**If workflow doesn't fit your needs:**
- This is YOUR template
- Modify `HUMAN_INSTRUCTIONS.md` (this file)
- Modify `AI_INSTRUCTIONS.md`
- Document changes in `docs/ARCHITECTURE.md`

---

**You're the architect. The AI adapts to you. Build something great.** 🚀
