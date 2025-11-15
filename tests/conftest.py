"""
Pytest configuration and shared fixtures
"""
import os
import pytest
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()


@pytest.fixture(scope="session")
def supabase_url():
    """Supabase project URL"""
    url = os.getenv("SUPABASE_URL")
    if not url:
        pytest.fail("SUPABASE_URL not set in environment")
    return url


@pytest.fixture(scope="session")
def supabase_key():
    """Supabase anon key"""
    key = os.getenv("SUPABASE_ANON_KEY")
    if not key:
        pytest.fail("SUPABASE_ANON_KEY not set in environment")
    return key


@pytest.fixture(scope="session")
def supabase_client(supabase_url, supabase_key) -> Client:
    """
    Supabase client instance
    
    This client is created once per test session and reused.
    """
    return create_client(supabase_url, supabase_key)


@pytest.fixture
def test_user_email():
    """Test user email"""
    return os.getenv("TEST_USER_EMAIL", "test@example.com")


@pytest.fixture
def test_user_password():
    """Test user password"""
    return os.getenv("TEST_USER_PASSWORD", "testpassword123")


@pytest.fixture
async def authenticated_user(supabase_client, test_user_email, test_user_password):
    """
    Create and authenticate a test user
    
    Cleans up after the test.
    """
    # Sign up test user
    response = supabase_client.auth.sign_up({
        "email": test_user_email,
        "password": test_user_password
    })
    
    if response.user:
        yield response.user
        
        # Cleanup: Sign out
        supabase_client.auth.sign_out()
    else:
        pytest.fail(f"Failed to create test user: {response.error}")
