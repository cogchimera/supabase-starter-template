#!/usr/bin/env python3
"""
Test Supabase Connection

Verifies that Supabase is running and accessible.
Run this after setup to ensure everything is configured correctly.
"""

import os
import sys
from dotenv import load_dotenv
from supabase import create_client

def test_connection():
    """Test connection to Supabase"""
    print("🔍 Testing Supabase connection...\n")
    
    # Load environment variables
    load_dotenv()
    
    # Get credentials
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_ANON_KEY")
    
    # Check if credentials exist
    if not url:
        print("❌ Error: SUPABASE_URL not found in .env file")
        print("   Run: cp .env.example .env")
        print("   Then edit .env with your Supabase credentials")
        sys.exit(1)
    
    if not key:
        print("❌ Error: SUPABASE_ANON_KEY not found in .env file")
        sys.exit(1)
    
    print(f"📍 URL: {url}")
    print(f"🔑 Key: {key[:20]}... (truncated)\n")
    
    # Try to connect
    try:
        client = create_client(url, key)
        print("✅ Supabase client created successfully")
        
        # Try a simple query
        print("🔍 Testing database query...")
        response = client.table('example_users').select('*').limit(1).execute()
        
        print("✅ Database query successful")
        print(f"   Found {len(response.data)} rows")
        
        print("\n🎉 All tests passed! Your Supabase connection is working.")
        return True
        
    except Exception as e:
        print(f"\n❌ Connection failed: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Check that Supabase is running:")
        print("   $ supabase status")
        print("2. Verify .env file has correct credentials")
        print("3. Run migrations:")
        print("   $ supabase db reset")
        return False


if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)
