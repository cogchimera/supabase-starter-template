# Testing Guide

**How testing works in this template**

---

## Quick Start

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_example.py

# Run specific test
pytest tests/test_example.py::test_supabase_connection

# Run only fast tests (skip slow ones)
pytest -m "not slow"

# Run with coverage
pytest --cov=.
```

---

## Test Structure

```
tests/
├── conftest.py              # Shared fixtures (Supabase client, test users)
├── test_example.py          # Example tests (delete/replace these)
└── test_your_feature.py     # Your tests go here
```

---

## When to Write Tests

### ✅ TDD Required (Tests BEFORE Code)

Write tests FIRST for:
- **Access control** - RLS policies, authentication
- **Business logic** - Date calculations, complex rules
- **Data integrity** - Validation, constraints
- **Security** - Input sanitization, authorization

### ⚠️ TDD Optional

Tests helpful but not mandatory for:
- API integrations
- Complex frontend state

### ❌ Skip TDD

Manual testing is better for:
- UI components
- Simple CRUD operations
- Styling

---

## Test Types

### Unit Tests

Test individual functions in isolation:

```python
def test_validate_email():
    """Test email validation logic"""
    assert validate_email("user@example.com") is True
    assert validate_email("invalid") is False
```

**When:** Testing pure functions, validation logic, calculations

### Integration Tests

Test how pieces work together (Supabase, database):

```python
@pytest.mark.integration
def test_rls_policy(supabase_client, authenticated_user):
    """Test RLS policy prevents unauthorized access"""
    # Insert as user A
    # Try to access as user B
    # Should be blocked
```

**When:** Testing RLS policies, database operations, API calls

---

## Using Fixtures

Fixtures provide reusable test setup:

```python
def test_example(supabase_client, authenticated_user):
    # supabase_client: Connected Supabase client
    # authenticated_user: Logged-in test user
    
    # Your test code here
    pass
```

**Available fixtures** (from conftest.py):
- `supabase_client` - Connected client
- `supabase_url` - Project URL
- `supabase_key` - API key
- `test_user_email` - Test email
- `test_user_password` - Test password
- `authenticated_user` - Logged-in user (async)

---

## Testing RLS Policies

**Pattern 1: Test policy allows correct access**

```python
def test_user_can_access_own_data(supabase_client, authenticated_user):
    """Users CAN access their own data"""
    # Insert record for authenticated user
    response = supabase_client.table('items').insert({
        'user_id': authenticated_user.id,
        'name': 'My Item'
    }).execute()
    
    # Should succeed
    assert response.data is not None
```

**Pattern 2: Test policy blocks incorrect access**

```python
def test_user_cannot_access_others_data(supabase_client):
    """Users CANNOT access other users' data"""
    fake_user_id = '00000000-0000-0000-0000-000000000000'
    
    # Try to query another user's data
    response = supabase_client.table('items')\
        .select('*')\
        .eq('user_id', fake_user_id)\
        .execute()
    
    # RLS filters it out (returns empty, not error)
    assert response.data == []
```

---

## Test Markers

Mark tests with decorators:

```python
@pytest.mark.integration
def test_database_integration():
    """Test hits real database"""
    pass

@pytest.mark.slow
def test_slow_operation():
    """Test takes >1 second"""
    pass

@pytest.mark.skip(reason="Not implemented yet")
def test_future_feature():
    """Test for planned feature"""
    pass
```

**Run specific markers:**
```bash
# Only integration tests
pytest -m integration

# Skip slow tests
pytest -m "not slow"

# Run multiple markers
pytest -m "integration and not slow"
```

---

## Parameterized Tests

Test multiple inputs efficiently:

```python
@pytest.mark.parametrize("input,expected", [
    ("valid@email.com", True),
    ("invalid", False),
    ("", False),
])
def test_email_validation(input, expected):
    assert validate_email(input) == expected
```

This runs 3 separate tests.

---

## Testing Patterns

### Pattern: Arrange-Act-Assert

```python
def test_feature():
    # Arrange: Set up test data
    user = create_test_user()
    item = create_test_item(user_id=user.id)
    
    # Act: Perform the action being tested
    result = update_item(item.id, new_name="Updated")
    
    # Assert: Verify the outcome
    assert result.success is True
    assert result.data['name'] == "Updated"
```

### Pattern: Test Edge Cases

```python
def test_edge_cases():
    # Boundary values
    assert validate_length("x" * 50) is True   # Max length
    assert validate_length("x" * 51) is False  # Over max
    
    # Empty/null
    assert validate_length("") is False
    assert validate_length(None) is False
    
    # Special characters
    assert validate_length("hello@#$") is True
```

### Pattern: Test Error Handling

```python
def test_error_handling():
    with pytest.raises(ValueError):
        process_invalid_data(None)
    
    with pytest.raises(PermissionError):
        access_unauthorized_resource()
```

---

## Environment Setup

Tests use `.env` file (copy from `.env.example`):

```bash
cp .env.example .env
# Edit .env with your test Supabase credentials
```

**Important:** Use a separate Supabase project or local instance for testing!

---

## CI/CD Integration

Tests run automatically on GitHub Actions (see `.github/workflows/test.yml`).

All tests must pass before merging pull requests.

---

## Troubleshooting

### "Tests fail with connection error"

**Check:**
- Supabase is running: `supabase status`
- `.env` has correct credentials
- Internet connection (if using cloud Supabase)

### "RLS tests always fail"

**Check:**
- Migration applied: `supabase db reset`
- Test user is authenticated (use `authenticated_user` fixture)
- Policy SQL is correct in migration file

### "Tests pass locally but fail in CI"

**Check:**
- `.env` values match what's in GitHub Secrets
- Supabase CLI version matches
- Python version matches (use same in CI)

---

## Best Practices

1. **One test, one assertion** (usually)
   - Makes failures easier to diagnose

2. **Clear test names**
   - `test_user_can_upload_profile_image` ✅
   - `test_upload` ❌

3. **Test behavior, not implementation**
   - Test what users can do
   - Don't test internal function calls

4. **Keep tests fast**
   - Use markers for slow tests
   - Mock external APIs when possible

5. **Clean up after tests**
   - Use fixtures that handle cleanup
   - Don't leave test data in database

---

## Example Test Session

```python
def test_user_profile_upload(supabase_client, authenticated_user):
    """
    Test: Users can upload profile images
    
    TDD Required: Yes (access control)
    
    Scenarios:
    - Happy path: Valid 1MB image uploads successfully
    - Edge case: 2MB image (at limit) uploads successfully
    - Error case: 3MB image rejected
    - Security: User B cannot upload to User A's profile
    """
    # Test implementation here...
```

This test would be written BEFORE implementing the upload feature.

---

## Further Reading

- [Pytest documentation](https://docs.pytest.org/)
- [Supabase Testing](https://supabase.com/docs/guides/testing)
- [Test-Driven Development (Wikipedia)](https://en.wikipedia.org/wiki/Test-driven_development)
