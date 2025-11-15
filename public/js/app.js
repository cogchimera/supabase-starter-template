/**
 * Main Application Logic
 * 
 * This is your entry point for application code.
 * Import and use the Supabase client from supabase-client.js
 */

import { supabase } from './supabase-client.js';

/**
 * Test Supabase connection
 */
async function testConnection() {
    const statusEl = document.getElementById('connection-status');
    
    try {
        // Try a simple query to test connection
        const { data, error } = await supabase
            .from('example_users')
            .select('count')
            .limit(1);
        
        if (error) {
            throw error;
        }
        
        // Success!
        statusEl.textContent = '✅ Connected to Supabase!';
        statusEl.className = 'status-success';
        
    } catch (error) {
        // Connection failed
        statusEl.textContent = `❌ Connection failed: ${error.message}`;
        statusEl.className = 'status-error';
        
        console.error('Supabase connection error:', error);
    }
}

/**
 * Initialize app when DOM is ready
 */
document.addEventListener('DOMContentLoaded', () => {
    console.log('App initialized');
    testConnection();
});

/**
 * Add your application logic below
 * 
 * Examples:
 * - Handle user authentication
 * - Load and display data
 * - Handle form submissions
 * - Real-time subscriptions
 */

// Example: Listen for auth state changes
supabase.auth.onAuthStateChange((event, session) => {
    console.log('Auth state changed:', event, session?.user);
});
