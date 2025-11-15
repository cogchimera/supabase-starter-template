/**
 * Supabase Client Initialization
 * 
 * This module creates and exports the Supabase client instance.
 * Import this in other modules that need to interact with Supabase.
 */

// Get environment variables
// Note: In production (Cloudflare Pages), these come from environment variables
// In development, they're loaded from .env via your dev server
const SUPABASE_URL = window.ENV?.PUBLIC_SUPABASE_URL || 'http://localhost:54321';
const SUPABASE_ANON_KEY = window.ENV?.PUBLIC_SUPABASE_ANON_KEY || 'your-anon-key-here';

// Create Supabase client
export const supabase = window.supabase.createClient(
    SUPABASE_URL,
    SUPABASE_ANON_KEY
);

// Export for debugging (remove in production)
console.log('Supabase client initialized:', {
    url: SUPABASE_URL,
    hasKey: !!SUPABASE_ANON_KEY
});
