CREATE TABLE IF NOT EXISTS special_orders (
    order_id    TEXT PRIMARY KEY,
    customer    TEXT NOT NULL,
    item        TEXT NOT NULL,
    status      TEXT NOT NULL CHECK (status IN ('ordered', 'arrived', 'picked up')),
    pickup_date TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    name  TEXT PRIMARY KEY,
    price REAL NOT NULL CHECK (price >= 0),
    stock INTEGER NOT NULL CHECK (stock >= 0)
);

CREATE TABLE IF NOT EXISTS change_requests (
    number      INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id    TEXT NOT NULL,
    new_date    TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO special_orders VALUES ('S100', 'Bob Hamelten', 'gel top coat, 12 pack', 'arrived', '2026-11-20');
INSERT OR IGNORE INTO special_orders VALUES ('S101', 'Leon Fierce', 'clear acrylic powder, 1 lb', 'ordered', '2026-11-24');
INSERT OR IGNORE INTO special_orders VALUES ('S102', 'Sho Tenma', 'UV lamp 48W', 'arrived', '2026-11-21');
INSERT OR IGNORE INTO special_orders VALUES ('S103', 'Anya Butlet', 'cuticle oil set', 'picked up', '2026-11-12');
INSERT OR IGNORE INTO special_orders VALUES ('S104', 'Elise Zakaria', 'drill bit set', 'ordered', '2026-11-28');

INSERT OR IGNORE INTO products VALUES ('gel top coat', 12.50, 30);
INSERT OR IGNORE INTO products VALUES ('clear acrylic powder', 28.00, 0);
INSERT OR IGNORE INTO products VALUES ('UV lamp 48W', 39.99, 6);
INSERT OR IGNORE INTO products VALUES ('cuticle oil', 6.75, 40);
INSERT OR IGNORE INTO products VALUES ('nail file 100 grit', 0.85, 200);
INSERT OR IGNORE INTO products VALUES ('drill bit set', 18.00, 9);