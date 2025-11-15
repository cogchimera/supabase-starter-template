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

---

## External API Integration Pattern

### Problem
Your app may depend on external APIs (payment, product lookup, email, SMS). These services:
- May change providers (pricing, reliability, features)
- Need consistent error handling
- Require testing strategies (mocking)

### Solution: Provider Pattern

**Create an abstract interface, implement concrete providers:**

```python
# services/product_lookup.py
from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class Product:
    barcode: str
    title: str
    description: str
    image_url: str
    price: float | None

class ProductLookupProvider(ABC):
    """Abstract provider for product lookup services"""

    @abstractmethod
    async def lookup(self, barcode: str) -> Product | None:
        """Look up product by barcode. Returns None if not found."""
        pass

class UPCItemDBProvider(ProductLookupProvider):
    """Implementation using UPCItemDB API"""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.upcitemdb.com"

    async def lookup(self, barcode: str) -> Product | None:
        # Implementation
        response = await fetch_from_api(...)
        if response.status == 404:
            return None
        return Product(...)

class MockProductProvider(ProductLookupProvider):
    """Mock provider for testing"""

    async def lookup(self, barcode: str) -> Product | None:
        # Return test data
        return Product(
            barcode=barcode,
            title="Test Product",
            description="Mock product for testing",
            image_url="https://via.placeholder.com/150",
            price=9.99
        )

# Usage
provider = UPCItemDBProvider(api_key=os.getenv("UPC_API_KEY"))
product = await provider.lookup("012345678905")
```

**Benefits:**
- ✅ Easy to swap providers (change 1 line)
- ✅ Easy to test (use MockProvider)
- ✅ Consistent error handling
- ✅ Type-safe with type hints

**Frontend equivalent:**
```javascript
// services/productLookup.js
class ProductLookupService {
    async lookup(barcode) {
        // Abstract method
        throw new Error("Must implement lookup()");
    }
}

class UPCItemDBService extends ProductLookupService {
    constructor(apiKey) {
        super();
        this.apiKey = apiKey;
    }

    async lookup(barcode) {
        const response = await fetch(
            `https://api.upcitemdb.com/prod/trial/lookup?upc=${barcode}`,
            { headers: { 'Authorization': `Bearer ${this.apiKey}` } }
        );

        if (!response.ok) return null;
        const data = await response.json();
        return {
            barcode,
            title: data.items[0].title,
            description: data.items[0].description,
            imageUrl: data.items[0].images[0],
            price: data.items[0].lowest_recorded_price
        };
    }
}

// Export singleton or factory
export const productLookup = new UPCItemDBService(
    window.ENV.UPC_API_KEY
);
```

---

## Passwordless Access Patterns

### Use Case
Some users need access without creating accounts:
- Share links (view-only access to specific resources)
- Guest checkout
- Temporary collaborators

### Implementation: Access Codes

**Database pattern:**
```sql
-- Add access_code to resource tables
ALTER TABLE gift_lists ADD COLUMN access_code uuid DEFAULT gen_random_uuid();
ALTER TABLE gift_lists ADD COLUMN access_code_expires_at timestamptz;

-- Create index for fast lookup
CREATE INDEX idx_gift_lists_access_code ON gift_lists(access_code);

-- RLS policy allowing access via code
CREATE POLICY "Allow access via valid code"
ON gift_lists FOR SELECT
TO anon, authenticated
USING (
    access_code = current_setting('request.jwt.claims', true)::json->>'access_code'
    AND (access_code_expires_at IS NULL OR access_code_expires_at > now())
);
```

**Frontend pattern:**
```javascript
// Extract access code from URL
const urlParams = new URLSearchParams(window.location.search);
const accessCode = urlParams.get('code');

// Include in Supabase requests
const { data, error } = await supabase
    .from('gift_lists')
    .select('*')
    .eq('access_code', accessCode)
    .single();

// Or set in custom header for RLS
const supabaseWithCode = createClient(url, key, {
    global: {
        headers: {
            'x-access-code': accessCode
        }
    }
});
```

**Access code generation:**
```python
# Backend: Generate secure access codes
import secrets

def generate_access_code() -> str:
    """Generate cryptographically secure access code"""
    return secrets.token_urlsafe(32)  # 32 bytes = 256 bits

# Or use UUID (less secure but readable)
import uuid
access_code = str(uuid.uuid4())
```

**Security considerations:**
- ✅ Use UUIDs or cryptographically secure tokens
- ✅ Set expiration dates when appropriate
- ✅ Log access (who accessed what, when)
- ✅ Allow revoking codes (delete or set expired)
- ❌ Don't use sequential IDs
- ❌ Don't use predictable patterns

---

## Anonymous User Tracking

### Use Case
Track actions by users without accounts:
- "Who bought this item?" (without requiring gifter account)
- Shopping cart persistence
- View history

### Implementation: Client-Side UUIDs

**Generate stable anonymous ID:**
```javascript
// utils/anonymousId.js
export function getAnonymousId() {
    const STORAGE_KEY = 'anonymous_user_id';

    // Check if ID exists
    let id = localStorage.getItem(STORAGE_KEY);

    if (!id) {
        // Generate new UUID
        id = crypto.randomUUID();
        localStorage.setItem(STORAGE_KEY, id);
    }

    return id;
}

// Usage in API calls
const anonymousId = getAnonymousId();

await supabase.from('purchases').insert({
    item_id: itemId,
    purchased_by_anonymous_id: anonymousId,
    purchased_at: new Date().toISOString()
});
```

**Database pattern:**
```sql
-- Track by either authenticated user OR anonymous ID
CREATE TABLE purchases (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    item_id uuid REFERENCES items(id),
    purchased_by_user_id uuid REFERENCES auth.users(id),
    purchased_by_anonymous_id uuid,
    purchased_at timestamptz DEFAULT now(),

    -- Exactly one must be set
    CHECK (
        (purchased_by_user_id IS NOT NULL AND purchased_by_anonymous_id IS NULL)
        OR
        (purchased_by_user_id IS NULL AND purchased_by_anonymous_id IS NOT NULL)
    )
);
```

**Claiming anonymous actions:**
```javascript
// When user signs up, claim their anonymous purchases
async function claimAnonymousPurchases(userId) {
    const anonymousId = getAnonymousId();

    await supabase
        .from('purchases')
        .update({
            purchased_by_user_id: userId,
            purchased_by_anonymous_id: null
        })
        .eq('purchased_by_anonymous_id', anonymousId);

    // Clear anonymous ID
    localStorage.removeItem('anonymous_user_id');
}
```

**Privacy considerations:**
- ✅ UUIDs are anonymous (not personally identifiable)
- ✅ Stored client-side only
- ✅ Can be cleared by user (clear browser data)
- ✅ Document in privacy policy

---

## Transactional Email Pattern

### Use Case
Send emails from backend (not client):
- Share links
- Notifications
- Password resets (custom)

### Implementation: Edge Function + Email Service

**Supabase Edge Function:**
```typescript
// supabase/functions/send-email/index.ts
import { serve } from 'https://deno.land/std@0.168.0/http/server.ts'

serve(async (req) => {
  const { to, subject, html } = await req.json()

  // Use Resend (or SendGrid, Mailgun, etc.)
  const res = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${Deno.env.get('RESEND_API_KEY')}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      from: 'noreply@yourapp.com',
      to,
      subject,
      html
    })
  })

  const data = await res.json()

  return new Response(
    JSON.stringify(data),
    { headers: { 'Content-Type': 'application/json' } }
  )
})
```

**Call from frontend:**
```javascript
const { data, error } = await supabase.functions.invoke('send-email', {
  body: {
    to: 'user@example.com',
    subject: 'Your Gift List Link',
    html: `<p>Here's your link: <a href="${shareUrl}">${shareUrl}</a></p>`
  }
})
```

**Email services comparison:**
- **Resend:** Modern API, generous free tier, great DX
- **SendGrid:** Established, 100 emails/day free
- **Mailgun:** Flexible, pay-as-you-go
- **AWS SES:** Cheapest at scale, complex setup

**Template pattern:**
```typescript
// Email templates
const templates = {
  shareLink: (data) => `
    <h1>You've been invited to view a gift list!</h1>
    <p>Click here: <a href="${data.url}">${data.url}</a></p>
  `,

  reminder: (data) => `
    <h1>Event reminder: ${data.eventName}</h1>
    <p>Coming up on ${data.eventDate}</p>
  `
}
```

---

## Image Handling Strategy

### Use Case
Support both:
- User-uploaded images (Supabase Storage)
- Remote URLs (product images from retailers)

### Database Pattern

```sql
CREATE TABLE items (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    title text NOT NULL,

    -- Image handling
    image_type text CHECK (image_type IN ('storage', 'remote', null)),
    image_storage_path text,  -- Path in Supabase Storage
    image_remote_url text,    -- External URL

    -- Validation: only one should be set
    CHECK (
        (image_type = 'storage' AND image_storage_path IS NOT NULL AND image_remote_url IS NULL)
        OR
        (image_type = 'remote' AND image_remote_url IS NOT NULL AND image_storage_path IS NULL)
        OR
        (image_type IS NULL AND image_storage_path IS NULL AND image_remote_url IS NULL)
    )
);
```

### Frontend Pattern

```javascript
// components/imageUpload.js
export async function handleImageInput(input, itemId) {
    // Check if it's a URL
    if (input.startsWith('http://') || input.startsWith('https://')) {
        // Save as remote URL
        await supabase.from('items').update({
            image_type: 'remote',
            image_remote_url: input,
            image_storage_path: null
        }).eq('id', itemId);

        return { type: 'remote', url: input };
    }

    // Otherwise, treat as file upload
    const file = input;  // Assume File object

    // Upload to Supabase Storage
    const path = `items/${itemId}/${file.name}`;
    const { data, error } = await supabase.storage
        .from('item-images')
        .upload(path, file, { upsert: true });

    if (error) throw error;

    // Get public URL
    const { data: urlData } = supabase.storage
        .from('item-images')
        .getPublicUrl(path);

    // Save to database
    await supabase.from('items').update({
        image_type: 'storage',
        image_storage_path: path,
        image_remote_url: null
    }).eq('id', itemId);

    return { type: 'storage', url: urlData.publicUrl };
}

// Display image (works for both types)
export function getImageUrl(item) {
    if (item.image_type === 'storage') {
        return supabase.storage
            .from('item-images')
            .getPublicUrl(item.image_storage_path)
            .data.publicUrl;
    }

    if (item.image_type === 'remote') {
        return item.image_remote_url;
    }

    return '/assets/placeholder.png';  // Fallback
}
```

### File Size Limits

```javascript
// Validation before upload
const MAX_FILE_SIZE = 5 * 1024 * 1024;  // 5MB

function validateImage(file) {
    if (file.size > MAX_FILE_SIZE) {
        throw new Error('Image must be under 5MB');
    }

    const validTypes = ['image/jpeg', 'image/png', 'image/webp'];
    if (!validTypes.includes(file.type)) {
        throw new Error('Image must be JPG, PNG, or WebP');
    }
}
```

### Storage Bucket Setup

```sql
-- Create bucket
INSERT INTO storage.buckets (id, name, public)
VALUES ('item-images', 'item-images', true);

-- RLS: Anyone can view
CREATE POLICY "Public read"
ON storage.objects FOR SELECT
TO public
USING (bucket_id = 'item-images');

-- RLS: Authenticated users can upload
CREATE POLICY "Authenticated upload"
ON storage.objects FOR INSERT
TO authenticated
WITH CHECK (bucket_id = 'item-images');
```

---

## Waitlist/Approval Workflow

### Use Case
Invite-only applications where:
- Anyone can sign up (waitlist)
- Admin approves accounts
- Approved users get full access

### Database Pattern

```sql
-- profiles table with approval tracking
CREATE TABLE profiles (
    id uuid PRIMARY KEY REFERENCES auth.users(id),
    email text NOT NULL,
    role text CHECK (role IN ('none', 'waitlist', 'user', 'admin')) DEFAULT 'waitlist',
    approved_at timestamptz,
    approved_by uuid REFERENCES profiles(id),
    requested_at timestamptz DEFAULT now(),

    -- Approved users have approved_at set
    CHECK (
        (role = 'waitlist' AND approved_at IS NULL)
        OR
        (role IN ('user', 'admin') AND approved_at IS NOT NULL)
    )
);

-- RLS: Users can read own profile
CREATE POLICY "Users read own profile"
ON profiles FOR SELECT
TO authenticated
USING (auth.uid() = id);

-- RLS: Only admins can update roles
CREATE POLICY "Admins manage approval"
ON profiles FOR UPDATE
TO authenticated
USING (
    EXISTS (
        SELECT 1 FROM profiles
        WHERE id = auth.uid()
        AND role = 'admin'
    )
);
```

### Frontend: Signup Flow

```javascript
// After Supabase signup
async function signUp(email, password) {
    const { data, error } = await supabase.auth.signUp({
        email,
        password
    });

    if (error) throw error;

    // Profile automatically created via database trigger or:
    await supabase.from('profiles').insert({
        id: data.user.id,
        email: data.user.email,
        role: 'waitlist',
        requested_at: new Date().toISOString()
    });

    // Show waitlist message
    return {
        status: 'waitlist',
        message: 'Thanks for signing up! You\'ll receive an email when approved.'
    };
}
```

### Admin Dashboard

```javascript
// Admin: Get waitlist users
async function getWaitlist() {
    const { data } = await supabase
        .from('profiles')
        .select('*')
        .eq('role', 'waitlist')
        .order('requested_at', { ascending: true });

    return data;
}

// Admin: Approve user
async function approveUser(userId) {
    const { data, error } = await supabase
        .from('profiles')
        .update({
            role: 'user',
            approved_at: new Date().toISOString(),
            approved_by: (await supabase.auth.getUser()).data.user.id
        })
        .eq('id', userId);

    if (error) throw error;

    // Optionally: Send approval email
    await supabase.functions.invoke('send-email', {
        body: {
            to: data.email,
            subject: 'Your account has been approved!',
            html: '<p>You can now log in...</p>'
        }
    });
}
```

### Login Flow with Approval Check

```javascript
async function signIn(email, password) {
    // Authenticate
    const { data: authData, error } = await supabase.auth.signInWithPassword({
        email,
        password
    });

    if (error) throw error;

    // Check approval status
    const { data: profile } = await supabase
        .from('profiles')
        .select('role, approved_at')
        .eq('id', authData.user.id)
        .single();

    if (profile.role === 'waitlist') {
        // Sign them out
        await supabase.auth.signOut();

        throw new Error('Your account is pending approval');
    }

    return { user: authData.user, profile };
}
```

### RLS: Restrict Features to Approved Users

```sql
-- Only approved users can create resources
CREATE POLICY "Approved users create lists"
ON gift_lists FOR INSERT
TO authenticated
WITH CHECK (
    EXISTS (
        SELECT 1 FROM profiles
        WHERE id = auth.uid()
        AND role IN ('user', 'admin')
        AND approved_at IS NOT NULL
    )
);
```
