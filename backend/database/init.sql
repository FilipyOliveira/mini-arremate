CREATE TABLE IF NOT EXISTS auctions (
  id SERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  initial_value NUMERIC(12,2),
  link TEXT,
  image_url TEXT,
  status TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);
