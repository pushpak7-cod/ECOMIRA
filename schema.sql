-- Users table
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  volunteer_id TEXT UNIQUE NOT NULL,
  full_name TEXT NOT NULL,
  aadhaar_number TEXT UNIQUE NOT NULL,
  dob TEXT,
  gender TEXT,
  mobile TEXT,
  email TEXT,
  ward TEXT,
  address TEXT,
  pincode TEXT,
  password_hash TEXT NOT NULL,
  eco_tokens INTEGER DEFAULT 0,
  eco_points INTEGER DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Government officials table
CREATE TABLE IF NOT EXISTS officials (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  official_id TEXT UNIQUE NOT NULL,
  full_name TEXT NOT NULL,
  ward_jurisdiction TEXT,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Initiatives table
CREATE TABLE IF NOT EXISTS initiatives (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  type TEXT NOT NULL,
  description TEXT,
  goals TEXT,
  date TEXT,
  time TEXT,
  location TEXT,
  ward TEXT,
  organizer TEXT,
  max_volunteers INTEGER,
  token_reward_type TEXT,
  banner_image TEXT,
  status TEXT DEFAULT 'upcoming',
  created_by INTEGER,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Initiative registrations
CREATE TABLE IF NOT EXISTS initiative_registrations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  initiative_id INTEGER,
  registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (initiative_id) REFERENCES initiatives(id),
  UNIQUE(user_id, initiative_id)
);

-- Token transactions
CREATE TABLE IF NOT EXISTS token_transactions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  transaction_type TEXT,
  tokens INTEGER,
  description TEXT,
  initiative_id INTEGER,
  activity_type TEXT,
  contribution_amount REAL,
  credited_by_official INTEGER,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Token redemptions
CREATE TABLE IF NOT EXISTS redemptions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  service_name TEXT,
  tokens_spent INTEGER,
  reference_number TEXT UNIQUE,
  status TEXT DEFAULT 'pending',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Community feed posts
CREATE TABLE IF NOT EXISTS community_posts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  post_type TEXT,
  content TEXT,
  ward TEXT,
  photo_path TEXT,
  video_path TEXT,
  support_count INTEGER DEFAULT 0,
  issue_status TEXT DEFAULT 'open',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Post supports tracking
CREATE TABLE IF NOT EXISTS post_supports (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  post_id INTEGER,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (post_id) REFERENCES community_posts(id),
  UNIQUE(user_id, post_id)
);

-- Notifications
CREATE TABLE IF NOT EXISTS notifications (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  message TEXT,
  is_read BOOLEAN DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);
