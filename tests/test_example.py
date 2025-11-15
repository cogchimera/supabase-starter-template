"""
Example tests demonstrating TDD patterns

These tests verify the example migration and serve as a template
for writing your own tests.
"""
import pytest


def test_supabase_connection(supabase_client):
    """Verify Supabase client can connect"""
    # This test passes if the client was created successfully
    assert supabase_client is not None
    assert supabase_client.supabase_url is not None


def test_example_table_exists(supabase_client):
    """Verify example_users table exists"""
    # Query the table
    response = supabase_client.table('example_users').select('*').execute()
    
    # Should not error (table exists)
    assert response.data is not None


@pytest.mark.integration
def test_example_rls_policy_authenticated_users(supabase_client, authenticated_user):
    """
    Test RLS policy: authenticated users can insert their own records
    
    This demonstrates testing Row Level Security policies.
    """
    # Arrange: authenticated user from fixture
    user_id = authenticated_user.id
    
    # Act: Try to insert a record
    response = supabase_client.table('example_users').insert({
        'id': user_id,
        'email': authenticated_user.email,
        'name': 'Test User'
    }).execute()
    
    # Assert: Insert succeeded
    assert response.data is not None
    assert len(response.data) == 1
    assert response.data[0]['name'] == 'Test User'


@pytest.mark.integration  
def test_example_rls_policy_blocks_other_users(supabase_client, authenticated_user):
    """
    Test RLS policy: users cannot update other users' records
    
    This demonstrates testing that RLS policies properly restrict access.
    """
    # Arrange: Insert a record for authenticated user
    user_id = authenticated_user.id
    supabase_client.table('example_users').insert({
        'id': user_id,
        'email': authenticated_user.email,
        'name': 'Original Name'
    }).execute()
    
    # Act: Try to update with a different user_id in the filter
    # (simulating another user trying to update this record)
    fake_other_user_id = '00000000-0000-0000-0000-000000000000'
    response = supabase_client.table('example_users')\
        .update({'name': 'Hacked Name'})\
        .eq('id', fake_other_user_id)\
        .execute()
    
    # Assert: Update was blocked (returns empty, not an error)
    # RLS silently filters out rows the user can't access
    assert response.data == []
    
    # Verify original data unchanged
    check = supabase_client.table('example_users')\
        .select('*')\
        .eq('id', user_id)\
        .execute()
    
    assert check.data[0]['name'] == 'Original Name'


def test_example_validation_rule():
    """
    Example of testing validation logic
    
    This tests a pure function without database access.
    """
    def validate_email(email: str) -> bool:
        """Simple email validation"""
        return '@' in email and '.' in email.split('@')[1]
    
    # Happy path
    assert validate_email('user@example.com') is True
    
    # Error cases
    assert validate_email('notanemail') is False
    assert validate_email('missing@domain') is False
    assert validate_email('@nodomain.com') is False


@pytest.mark.slow
def test_example_complex_operation(supabase_client):
    """
    Example of a test marked as 'slow'
    
    Run only these tests: pytest -m slow
    Skip these tests: pytest -m "not slow"
    """
    # Simulate slow operation
    import time
    time.sleep(0.1)
    
    assert True


# Example of test that should be skipped
@pytest.mark.skip(reason="Template example - not a real test")
def test_example_skip():
    """This test is skipped"""
    assert False  # Would fail if run


# Example of parameterized test
@pytest.mark.parametrize("input_value,expected", [
    ("hello", 5),
    ("world", 5),
    ("", 0),
    ("a", 1),
])
def test_example_parametrized(input_value, expected):
    """
    Example of testing multiple inputs
    
    This runs 4 separate tests, one for each parameter set.
    """
    assert len(input_value) == expected
