-- SaigonBite Fulfillment Subsystem SQLite DDL & Seed Data
-- Author: Huynh Tran Thien Phu (524H0023) — UC #8 (KDS) & UC #10 (Shipper / COD)

PRAGMA foreign_keys = ON;

-- 1. Core reference tables needed for standalone fulfillment verification
CREATE TABLE IF NOT EXISTS hubs (
    hub_id          TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    district        TEXT NOT NULL,
    latitude        REAL NOT NULL,
    longitude       REAL NOT NULL,
    capacity_limit  INTEGER NOT NULL CHECK (capacity_limit >= 10),
    active_orders   INTEGER NOT NULL DEFAULT 0 CHECK (active_orders >= 0)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id        TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL,
    hub_id          TEXT NOT NULL,
    status          TEXT NOT NULL CHECK (
                        status IN (
                            'PLACED', 'CONFIRMED', 'PREPARING',
                            'READY_FOR_PICKUP', 'IN_TRANSIT',
                            'DELIVERED', 'FAILED_DELIVERY', 'CANCELLED'
                        )
                    ),
    payment_method  TEXT NOT NULL CHECK (payment_method IN ('COD', 'DOMESTIC_GATEWAY', 'INTERNATIONAL_GATEWAY')),
    grand_total_vnd REAL NOT NULL CHECK (grand_total_vnd >= 0),
    rack_slot       TEXT,
    qr_code         TEXT UNIQUE,
    created_at      TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id)
);

-- 2. UC #8: Kitchen Display System station tickets
CREATE TABLE IF NOT EXISTS prep_tickets (
    ticket_id       TEXT PRIMARY KEY,
    order_id        TEXT NOT NULL,
    hub_id          TEXT NOT NULL,
    menu_item_id    TEXT NOT NULL,
    item_name       TEXT NOT NULL,
    quantity        INTEGER NOT NULL CHECK (quantity >= 1),
    station         TEXT NOT NULL CHECK (station IN ('BROTH', 'GRILL', 'ASSEMBLY')),
    state           TEXT NOT NULL DEFAULT 'PENDING' CHECK (
                        state IN ('PENDING', 'IN_PREPARATION', 'COOKED', 'ARCHIVED')
                    ),
    cook_id         TEXT,
    created_at      TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at    TEXT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id)
);

-- 3. UC #10: Shippers, Delivery Assignments & COD Ledger
CREATE TABLE IF NOT EXISTS shippers (
    shipper_id          TEXT PRIMARY KEY,
    full_name           TEXT NOT NULL,
    phone_number        TEXT NOT NULL UNIQUE,
    vehicle_plate       TEXT NOT NULL,
    latitude            REAL NOT NULL,
    longitude           REAL NOT NULL,
    is_available        INTEGER NOT NULL DEFAULT 1 CHECK (is_available IN (0, 1)),
    shift_locked        INTEGER NOT NULL DEFAULT 0 CHECK (shift_locked IN (0, 1)),
    daily_cash_balance  REAL NOT NULL DEFAULT 0.0 CHECK (daily_cash_balance >= 0)
);

CREATE TABLE IF NOT EXISTS delivery_assignments (
    assignment_id           TEXT PRIMARY KEY,
    order_id                TEXT NOT NULL UNIQUE,
    hub_id                  TEXT NOT NULL,
    shipper_id              TEXT,
    expected_qr_code        TEXT NOT NULL UNIQUE,
    cod_amount_vnd          REAL NOT NULL DEFAULT 0.0 CHECK (cod_amount_vnd >= 0 AND cod_amount_vnd <= 500000),
    status                  TEXT NOT NULL DEFAULT 'PENDING_DISPATCH' CHECK (
                                status IN ('PENDING_DISPATCH', 'ASSIGNED', 'IN_TRANSIT', 'DELIVERED', 'FAILED_DELIVERY')
                            ),
    failed_contact_attempts INTEGER NOT NULL DEFAULT 0 CHECK (failed_contact_attempts BETWEEN 0 AND 3),
    failure_reason          TEXT,
    proof_of_delivery       TEXT,
    last_latitude           REAL,
    last_longitude          REAL,
    picked_up_at            TEXT,
    completed_at            TEXT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id),
    FOREIGN KEY (shipper_id) REFERENCES shippers(shipper_id)
);

CREATE TABLE IF NOT EXISTS cash_ledger_entries (
    entry_id        TEXT PRIMARY KEY,
    shipper_id      TEXT NOT NULL,
    order_id        TEXT NOT NULL,
    amount_vnd      REAL NOT NULL CHECK (amount_vnd >= 0),
    entry_type      TEXT NOT NULL CHECK (entry_type IN ('COLLECTION', 'RECONCILIATION')),
    receipt_code    TEXT NOT NULL UNIQUE,
    recorded_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (shipper_id) REFERENCES shippers(shipper_id)
);

-- 4. Sample Seed Data
INSERT OR IGNORE INTO hubs (hub_id, name, district, latitude, longitude, capacity_limit, active_orders)
VALUES
    ('HUB-001', 'District 1 Central Hub', 'District 1', 10.7769, 106.7009, 30, 6),
    ('HUB-002', 'District 7 South Hub',   'District 7', 10.7340, 106.7218, 25, 3);

INSERT OR IGNORE INTO shippers (shipper_id, full_name, phone_number, vehicle_plate, latitude, longitude, is_available, shift_locked, daily_cash_balance)
VALUES
    ('SHP-001', 'Le Minh Tuan',  '0909888777', '59X3-123.45', 10.7780, 106.7015, 1, 0, 0.0),
    ('SHP-002', 'Tran Hoang Nam','0912333444', '59D2-987.65', 10.7810, 106.6950, 1, 0, 125000.0);

INSERT OR IGNORE INTO orders (order_id, customer_id, hub_id, status, payment_method, grand_total_vnd, rack_slot, qr_code)
VALUES
    ('ORD-2026-0001', 'CUST-001', 'HUB-001', 'CONFIRMED', 'COD', 222500.0, NULL, NULL),
    ('ORD-2026-0002', 'CUST-002', 'HUB-001', 'READY_FOR_PICKUP', 'DOMESTIC_GATEWAY', 180000.0, 'RACK-A1', 'QR-HUB-001-ORD2026-RACK-A1');

INSERT OR IGNORE INTO prep_tickets (ticket_id, order_id, hub_id, menu_item_id, item_name, quantity, station, state)
VALUES
    ('TKT-0001', 'ORD-2026-0001', 'HUB-001', 'MI-001', 'Pho Bo Dac Biet',    2, 'BROTH', 'PENDING'),
    ('TKT-0002', 'ORD-2026-0001', 'HUB-001', 'MI-002', 'Banh Mi Thit Nuong', 1, 'GRILL', 'PENDING');
