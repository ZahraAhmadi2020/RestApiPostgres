-- Enable UUID extension for generating unique IDs
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Drop existing table to ensure clean schema
DROP TABLE IF EXISTS records;

-- Create records table for two-way chat
CREATE TABLE records (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title VARCHAR(255) NOT NULL,
    payload JSONB NOT NULL,
    sender VARCHAR(50) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Create indexes for faster queries
CREATE INDEX idx_records_sender ON records(sender);
CREATE INDEX idx_records_created_at ON records(created_at);

-- Insert sample chat messages
INSERT INTO records (title, payload, sender) VALUES 
('Welcome to Support', '{"text": "Hi! How can I assist you today?"}', 'Agent'),
('Login Issue', '{"text": "I can''t log in to my account."}', 'User'),
('Support Response', '{"text": "Please try resetting your password via settings."}', 'Agent')
ON CONFLICT (id) DO NOTHING;