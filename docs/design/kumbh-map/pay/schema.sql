-- One row for each browser that says it has paid. "held" is 1 after a payment was not found: the next one waits for the owner. "id" is a hash, so this table alone opens nothing.
CREATE TABLE IF NOT EXISTS orders (id TEXT PRIMARY KEY, code TEXT NOT NULL UNIQUE, state TEXT NOT NULL CHECK (state IN ('waiting','paid','refused','closed')), utr TEXT UNIQUE, held INTEGER NOT NULL DEFAULT 0, sent INTEGER NOT NULL, decided INTEGER);
-- Every payment number that has opened the files. A number works once.
CREATE TABLE IF NOT EXISTS used (utr TEXT PRIMARY KEY, at INTEGER NOT NULL);
