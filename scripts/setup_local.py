#!/usr/bin/env python3
"""
Local Development Setup Script

Automates the setup process for local development.
"""

import os
import subprocess
import sys


def run_command(cmd, description, check=True):
    """Run a shell command and handle errors"""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print(f"{'='*60}")
    print(f"Running: {cmd}\n")
    
    result = subprocess.run(cmd, shell=True, capture_output=False)
    
    if check and result.returncode != 0:
        print(f"\n❌ Failed: {description}")
        sys.exit(1)
    
    return result.returncode == 0


def main():
    print("""
╔══════════════════════════════════════════════════════════╗
║     Supabase TDD AI Starter - Local Setup               ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("📝 Creating .env file from .env.example...")
        run_command('cp .env.example .env', 'Copy environment template')
        print("\n⚠️  Important: Edit .env with your Supabase credentials!")
        print("   After 'supabase start', update SUPABASE_URL and SUPABASE_ANON_KEY")
    else:
        print("✅ .env file already exists")
    
    # Check if supabase is installed
    print("\n🔍 Checking for Supabase CLI...")
    if run_command('which supabase', 'Check Supabase CLI', check=False):
        print("✅ Supabase CLI found")
    else:
        print("\n❌ Supabase CLI not found")
        print("\nInstall it:")
        print("  macOS:   brew install supabase/tap/supabase")
        print("  Windows: scoop install supabase")
        print("  Other:   npm install -g supabase")
        sys.exit(1)
    
    # Initialize Supabase (if not already)
    if not os.path.exists('supabase/.gitignore'):
        run_command('supabase init', 'Initialize Supabase')
    else:
        print("✅ Supabase already initialized")
    
    # Start Supabase
    run_command('supabase start', 'Start local Supabase')
    
    # Create Python virtual environment
    if not os.path.exists('venv'):
        run_command('python -m venv venv', 'Create virtual environment')
    else:
        print("✅ Virtual environment already exists")
    
    # Activate and install dependencies
    if os.name == 'nt':  # Windows
        activate_cmd = 'venv\\Scripts\\activate &&'
    else:  # macOS/Linux
        activate_cmd = 'source venv/bin/activate &&'
    
    run_command(
        f'{activate_cmd} pip install -r requirements.txt',
        'Install Python dependencies'
    )
    
    # Run migrations
    run_command('supabase db reset', 'Apply database migrations')
    
    # Test connection
    run_command(
        f'{activate_cmd} python scripts/test_connection.py',
        'Test Supabase connection'
    )
    
    # Run tests
    run_command(f'{activate_cmd} pytest tests/', 'Run test suite')
    
    print("""
╔══════════════════════════════════════════════════════════╗
║     ✅ Setup Complete!                                   ║
╚══════════════════════════════════════════════════════════╝

Next steps:

1. Update .env with Supabase credentials (if not done)
2. Start development server:
   $ python -m http.server 8000 --directory public
3. Visit: http://localhost:8000
4. Start building:
   $ Say to AI: "begin next feature"

Useful commands:
- supabase status     # Check Supabase status
- supabase studio     # Open Supabase Studio (database UI)
- pytest              # Run tests
- supabase db reset   # Reset database (reapply migrations)

Happy coding! 🚀
    """)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
