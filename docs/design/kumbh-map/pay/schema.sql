-- One row for each browser that says it has paid. "id" is a hash, so this table alone opens nothing.
CREATE TABLE IF NOT EXISTS orders (id TEXT PRIMARY KEY, code TEXT NOT NULL UNIQUE, state TEXT NOT NULL CHECK (state IN ('waiting','paid','refused','closed')), utr TEXT UNIQUE, sent INTEGER NOT NULL, decided INTEGER);
-- Every payment number that has ever opened the files. A number works once, for ever.
CREATE TABLE IF NOT EXISTS used (utr TEXT PRIMARY KEY, at INTEGER NOT NULL);
