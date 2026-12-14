CREATE TABLE IF NOT EXISTS users ( 
    id SERIAL PRIMARY KEY, 
    username VARCHAR(50) UNIQUE NOT NULL, 
    password_hash VARCHAR(255) NOT NULL, 
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
); 
INSERT INTO users (username, password_hash) VALUES 
('user1', '$2b$12$TsHAawHk7nSO0KYxPbqOJurNCzai4t0SveU7u6C7OgRfQfZuqdJdu'), 
('user2', '$2b$12$z4QskCD/l014yNBQ1bq0eeUizwTjY0gXuImqY4s5TOYRJ0.fII3sO') 
ON CONFLICT (username) DO NOTHING; 
