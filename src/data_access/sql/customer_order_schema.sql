-- SaigonBite Customer & Ordering Subsystem SQLite DDL & Seed Data
-- Scope: UC #1 (Register Customer & Manage Addresses) & UC #3 (Place an Order)
-- Owner: Member 1 (524H0003) | SQL Schema Integration Support: Member 2 (524H0023)

PRAGMA foreign_keys = ON;

-- 1. UC #1: Customers (Single-Table Inheritance: LocalCustomer & ForeignTourist)
CREATE TABLE IF NOT EXISTS customers (
    customer_id     TEXT PRIMARY KEY,
    customer_type   TEXT NOT NULL CHECK (customer_type IN ('LOCAL', 'TOURIST')),
    full_name       TEXT NOT NULL,
    password_hash   TEXT NOT NULL,
    phone_number    TEXT UNIQUE,
    email           TEXT UNIQUE,
    passport_number TEXT UNIQUE,
    hotel_address   TEXT,
    account_state   TEXT NOT NULL DEFAULT 'PENDING_OTP' CHECK (
                        account_state IN ('PENDING_OTP', 'ACTIVE', 'SUSPENDED')
                    ),
    created_at      TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (
        (customer_type = 'LOCAL' AND phone_number IS NOT NULL) OR
        (customer_type = 'TOURIST' AND email IS NOT NULL AND passport_number IS NOT NULL)
    )
);

-- 2. UC #1: Delivery Addresses (Geocoded, Default Flag, Soft-Archive)
CREATE TABLE IF NOT EXISTS addresses (
    address_id      TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL,
    street          TEXT NOT NULL,
    district        TEXT NOT NULL,
    location_type   TEXT NOT NULL CHECK (location_type IN ('HOME', 'OFFICE', 'HOTEL')),
    latitude        REAL NOT NULL DEFAULT 10.7769,
    longitude       REAL NOT NULL DEFAULT 106.7009,
    is_default      INTEGER NOT NULL DEFAULT 0 CHECK (is_default IN (0, 1)),
    is_archived     INTEGER NOT NULL DEFAULT 0 CHECK (is_archived IN (0, 1)),
    delivery_note   TEXT DEFAULT '',
    created_at      TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE
);

-- 3. UC #3: Vouchers (Single-voucher rule, food-subtotal only — Assumption A-03)
CREATE TABLE IF NOT EXISTS vouchers (
    code            TEXT PRIMARY KEY,
    discount_type   TEXT NOT NULL CHECK (discount_type IN ('PERCENTAGE', 'FIXED')),
    discount_value  REAL NOT NULL CHECK (discount_value > 0),
    applicable_brands TEXT NOT NULL, -- comma-separated brand IDs, e.g. 'BR-001'
    min_spend_vnd   REAL NOT NULL DEFAULT 0 CHECK (min_spend_vnd >= 0),
    max_usage       INTEGER NOT NULL CHECK (max_usage >= 1),
    used_count      INTEGER NOT NULL DEFAULT 0 CHECK (used_count >= 0 AND used_count <= max_usage),
    is_active       INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1))
);

-- 4. UC #3: Order Line Items
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id   TEXT PRIMARY KEY,
    order_id        TEXT NOT NULL,
    menu_item_id    TEXT NOT NULL,
    brand_id        TEXT NOT NULL,
    item_name       TEXT NOT NULL,
    quantity        INTEGER NOT NULL CHECK (quantity >= 1),
    unit_price_vnd  REAL NOT NULL CHECK (unit_price_vnd > 0),
    line_total_vnd  REAL NOT NULL CHECK (line_total_vnd > 0)
);

-- 5. UC #3: Payment Transactions (Domestic / International 3DS / COD <= 500k)
CREATE TABLE IF NOT EXISTS payment_transactions (
    transaction_id    TEXT PRIMARY KEY,
    order_id          TEXT NOT NULL UNIQUE,
    method            TEXT NOT NULL CHECK (
                          method IN ('COD', 'DOMESTIC_GATEWAY', 'INTERNATIONAL_GATEWAY')
                      ),
    amount_vnd        REAL NOT NULL CHECK (amount_vnd >= 0),
    state             TEXT NOT NULL DEFAULT 'PENDING' CHECK (
                          state IN ('PENDING', 'AUTHORIZED', 'FAILED', 'COD_PENDING', 'COD_COLLECTED')
                      ),
    gateway_reference TEXT,
    created_at        TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (method != 'COD' OR amount_vnd <= 500000)
);

-- 6. Sample Seed Data
INSERT OR IGNORE INTO customers (
    customer_id, customer_type, full_name, password_hash, phone_number, email, passport_number, hotel_address, account_state
) VALUES
    ('CUST-001', 'LOCAL',   'Nguyen Van A', 'sha256:demo_local',   '0901234567', NULL,               NULL,       NULL,            'ACTIVE'),
    ('CUST-002', 'TOURIST', 'John Doe',     'sha256:demo_tourist', NULL,         'john@example.com', 'A1234567', 'Hotel Majestic','ACTIVE');

INSERT OR IGNORE INTO addresses (
    address_id, customer_id, street, district, location_type, latitude, longitude, is_default, delivery_note
) VALUES
    ('ADDR-001', 'CUST-001', '123 Le Loi',     'District 1', 'HOME',  10.7731, 106.7000, 1, 'Call at guard gate'),
    ('ADDR-002', 'CUST-002', '1 Dong Khoi',    'District 1', 'HOTEL', 10.7719, 106.7061, 1, 'Leave at lobby reception');

INSERT OR IGNORE INTO vouchers (
    code, discount_type, discount_value, applicable_brands, min_spend_vnd, max_usage, used_count, is_active
) VALUES
    ('SAIGON20', 'PERCENTAGE', 20.0, 'BR-001', 100000.0, 100, 0, 1),
    ('FLAT30K',  'FIXED',   30000.0, 'BR-001,BR-002', 150000.0, 50, 0, 1);

INSERT OR IGNORE INTO order_items (
    order_item_id, order_id, menu_item_id, brand_id, item_name, quantity, unit_price_vnd, line_total_vnd
) VALUES
    ('OI-0001', 'ORD-2026-0001', 'MI-001', 'BR-001', 'Pho Bo Dac Biet',    2, 75000.0, 150000.0),
    ('OI-0002', 'ORD-2026-0001', 'MI-002', 'BR-002', 'Banh Mi Thit Nuong', 1, 45000.0,  45000.0);

INSERT OR IGNORE INTO payment_transactions (
    transaction_id, order_id, method, amount_vnd, state, gateway_reference
) VALUES
    ('TXN-0001', 'ORD-2026-0001', 'COD',              222500.0, 'COD_PENDING', NULL),
    ('TXN-0002', 'ORD-2026-0002', 'DOMESTIC_GATEWAY', 180000.0, 'AUTHORIZED',  'VNPAY-20261126-881');
