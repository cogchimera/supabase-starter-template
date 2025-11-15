-- Example migration demonstrating patterns
-- Replace this with your actual schema

-- Create example table
CREATE TABLE IF NOT EXISTS public.example_users (
    id uuid PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    email text NOT NULL,
    name text,
    created_at timestamptz DEFAULT now(),
    updated_at timestamptz DEFAULT now()
);

-- Enable RLS
ALTER TABLE public.example_users ENABLE ROW LEVEL SECURITY;

-- RLS Policy: Users can view their own record
CREATE POLICY "Users can view own record"
ON public.example_users
FOR SELECT
TO authenticated
USING (auth.uid() = id);

-- RLS Policy: Users can insert their own record
CREATE POLICY "Users can insert own record"
ON public.example_users
FOR INSERT
TO authenticated
WITH CHECK (auth.uid() = id);

-- RLS Policy: Users can update their own record
CREATE POLICY "Users can update own record"
ON public.example_users
FOR UPDATE
TO authenticated
USING (auth.uid() = id)
WITH CHECK (auth.uid() = id);

-- Create updated_at trigger function
CREATE OR REPLACE FUNCTION public.handle_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = now();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Attach trigger to table
CREATE TRIGGER set_updated_at
    BEFORE UPDATE ON public.example_users
    FOR EACH ROW
    EXECUTE FUNCTION public.handle_updated_at();

-- Add comment documenting the table
COMMENT ON TABLE public.example_users IS 'Example table - replace with your schema';
