-- Enable pgvector
CREATE EXTENSION IF NOT EXISTS vector;

-- Create table
CREATE TABLE IF NOT EXISTS documents (
    content TEXT,
    embedding VECTOR(3)
);

-- Insert sample vectors
INSERT INTO documents VALUES
('I love coding', '[0.8, 0.7, 0.2]'),
('I love programming', '[0.9, 0.8, 0.3]'),
('I love Python', '[0.9, 0.9, 0.1]');

-- Vector similarity search
SELECT content,
       1 - (embedding <=> '[0.9, 0.9, 0.1]') AS score
FROM documents
ORDER BY score DESC;

#psql -U postgres -d postgres -f expt10.sql