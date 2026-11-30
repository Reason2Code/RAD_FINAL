-- SaigonBite Platform Management Subsystem SQLite DDL, Views & Seed Data
-- Author: Pham Nguyen Khanh Dang (524H0006) — UC #14 (Manage Brands & Menu Catalog) & UC #16 (Produce Management Reports)

PRAGMA foreign_keys = ON;

-- 1. Core shared reference table (mirrors fulfillment_schema.sql for standalone or unified init)
CREATE TABLE IF NOT EXISTS hubs (
    hub_id          TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    district        TEXT NOT NULL,
    latitude        REAL NOT NULL,
    longitude       REAL NOT NULL,
    capacity_limit  INTEGER NOT NULL CHECK (capacity_limit >= 10),
    active_orders   INTEGER NOT NULL DEFAULT 0 CHECK (active_orders >= 0)
);

-- 2. UC #14: Virtual Brands hosted by Cloud Kitchen Hubs (Soft-Archive CRUD)
CREATE TABLE IF NOT EXISTS virtual_brands (
    brand_id          TEXT PRIMARY KEY,
    brand_name        TEXT NOT NULL CHECK (TRIM(brand_name) <> ''),
    assigned_hub_id   TEXT NOT NULL,
    cuisine_type      TEXT NOT NULL CHECK (TRIM(cuisine_type) <> ''),
    brand_description TEXT,
    is_archived       INTEGER NOT NULL DEFAULT 0 CHECK (is_archived IN (0, 1)),
    archived_at       TEXT,
    created_at        TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at        TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (is_archived = 1 OR archived_at IS NULL),
    FOREIGN KEY (assigned_hub_id) REFERENCES hubs(hub_id)
);

-- Enforces active brand-name uniqueness within the same hub (CatalogService rule)
CREATE UNIQUE INDEX IF NOT EXISTS uq_active_brand_name_per_hub
    ON virtual_brands (assigned_hub_id, LOWER(brand_name))
    WHERE is_archived = 0;

-- 3. UC #14: Menu Items with Station Mapping & Real-Time Stockout State (US-18 / A-06)
CREATE TABLE IF NOT EXISTS menu_items (
    item_id             TEXT PRIMARY KEY,
    brand_id            TEXT NOT NULL,
    item_name           TEXT NOT NULL CHECK (TRIM(item_name) <> ''),
    item_description    TEXT NOT NULL DEFAULT '',
    station_type        TEXT NOT NULL CHECK (station_type IN ('BROTH', 'GRILL', 'ASSEMBLY')),
    item_base_price_vnd REAL NOT NULL CHECK (item_base_price_vnd > 0),
    item_state          TEXT NOT NULL DEFAULT 'AVAILABLE' CHECK (
                            item_state IN ('AVAILABLE', 'OUT_OF_STOCK', 'ARCHIVED')
                        ),
    is_available        INTEGER NOT NULL DEFAULT 1 CHECK (is_available IN (0, 1)),
    is_archived         INTEGER NOT NULL DEFAULT 0 CHECK (is_archived IN (0, 1)),
    archived_at         TEXT,
    created_at          TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at          TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (
        (item_state = 'AVAILABLE'    AND is_available = 1 AND is_archived = 0 AND archived_at IS NULL) OR
        (item_state = 'OUT_OF_STOCK' AND is_available = 0 AND is_archived = 0 AND archived_at IS NULL) OR
        (item_state = 'ARCHIVED'     AND is_available = 0 AND is_archived = 1)
    ),
    FOREIGN KEY (brand_id) REFERENCES virtual_brands(brand_id)
);

-- Enforces active menu-item name uniqueness within the same virtual brand (CatalogService rule)
CREATE UNIQUE INDEX IF NOT EXISTS uq_active_item_name_per_brand
    ON menu_items (brand_id, LOWER(item_name))
    WHERE is_archived = 0;

-- 4. UC #16: Immutable Daily Cutoff COD Reconciliation Audit Snapshots
CREATE TABLE IF NOT EXISTS cod_reconciliation_snapshots (
    snapshot_id         TEXT PRIMARY KEY,
    hub_id              TEXT, -- NULL denotes platform-wide daily cutoff audit
    start_date          TEXT,
    end_date            TEXT,
    total_cod_orders    INTEGER NOT NULL DEFAULT 0 CHECK (total_cod_orders >= 0),
    expected_cod_vnd    REAL NOT NULL DEFAULT 0.0 CHECK (expected_cod_vnd >= 0),
    collected_cod_vnd   REAL NOT NULL DEFAULT 0.0 CHECK (collected_cod_vnd >= 0),
    remitted_cash_vnd   REAL NOT NULL DEFAULT 0.0 CHECK (remitted_cash_vnd >= 0),
    variance_vnd        REAL NOT NULL DEFAULT 0.0,
    status              TEXT NOT NULL CHECK (
                            status IN ('RECONCILED', 'VARIANCE_DETECTED', 'NO_COD_TRANSACTIONS')
                        ),
    state               TEXT NOT NULL DEFAULT 'ARCHIVED_LEDGER' CHECK (
                            state IN ('FILTERING', 'QUERYING_AGGREGATES', 'REPORT_RENDERED', 'ARCHIVED_LEDGER')
                        ),
    is_locked_in_ledger INTEGER NOT NULL DEFAULT 1 CHECK (is_locked_in_ledger IN (0, 1)),
    archived_at         TEXT,
    generated_at        TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (
        is_locked_in_ledger = 0 OR
        (state = 'ARCHIVED_LEDGER' AND archived_at IS NOT NULL)
    ),
    FOREIGN KEY (hub_id) REFERENCES hubs(hub_id)
);

-- Prevent mutation or physical deletion of locked financial audit snapshots
CREATE TRIGGER IF NOT EXISTS trg_prevent_locked_snapshot_update
BEFORE UPDATE ON cod_reconciliation_snapshots
WHEN OLD.is_locked_in_ledger = 1
BEGIN
    SELECT RAISE(ABORT, 'Locked COD reconciliation snapshot is immutable.');
END;

CREATE TRIGGER IF NOT EXISTS trg_prevent_locked_snapshot_delete
BEFORE DELETE ON cod_reconciliation_snapshots
WHEN OLD.is_locked_in_ledger = 1
BEGIN
    SELECT RAISE(ABORT, 'Locked COD reconciliation snapshot cannot be deleted.');
END;

-- 5. UC #16: Read-Only Analytics SQL Views (used in unified saigonbite_all.db)
CREATE VIEW IF NOT EXISTS vw_hub_utilization AS
SELECT
    h.hub_id,
    h.name AS hub_name,
    h.district,
    h.active_orders,
    h.capacity_limit AS max_capacity,
    ROUND((CAST(h.active_orders AS REAL) / h.capacity_limit) * 100.0, 2) AS utilization_percent,
    CASE
        WHEN (CAST(h.active_orders AS REAL) / h.capacity_limit) >= 0.90 THEN 1
        ELSE 0
    END AS is_busy
FROM hubs h;

CREATE VIEW IF NOT EXISTS vw_brand_sales_summary AS
SELECT
    vb.brand_id,
    vb.brand_name,
    COALESCE(o.hub_id, vb.assigned_hub_id) AS hub_id,
    COUNT(DISTINCT o.order_id) AS submitted_orders,
    SUM(CASE WHEN o.status NOT IN ('CANCELLED', 'FAILED_DELIVERY') THEN oi.quantity ELSE 0 END) AS units_sold,
    SUM(CASE WHEN o.status NOT IN ('CANCELLED', 'FAILED_DELIVERY') THEN oi.line_total_vnd ELSE 0.0 END) AS gross_brand_revenue_vnd
FROM virtual_brands vb
LEFT JOIN order_items oi ON oi.brand_id = vb.brand_id
LEFT JOIN orders o ON o.order_id = oi.order_id
GROUP BY vb.brand_id, vb.brand_name, COALESCE(o.hub_id, vb.assigned_hub_id);

CREATE VIEW IF NOT EXISTS vw_cod_reconciliation_source AS
SELECT
    o.hub_id,
    COUNT(o.order_id) AS total_cod_orders,
    COALESCE(SUM(pt.amount_vnd), 0.0) AS expected_cod_vnd,
    COALESCE(SUM(CASE WHEN pt.state = 'COD_COLLECTED' THEN pt.amount_vnd ELSE 0.0 END), 0.0) AS collected_cod_vnd
FROM orders o
JOIN payment_transactions pt ON pt.order_id = o.order_id
WHERE pt.method = 'COD'
  AND o.status NOT IN ('CANCELLED', 'FAILED_DELIVERY')
GROUP BY o.hub_id;

-- 6. Sample Seed Data (aligned with HUB-001/002, BR-001/002, MI-001/002 across subsystems)
INSERT OR IGNORE INTO hubs (hub_id, name, district, latitude, longitude, capacity_limit, active_orders)
VALUES
    ('HUB-001', 'District 1 Central Hub', 'District 1', 10.7769, 106.7009, 30, 6),
    ('HUB-002', 'District 7 South Hub',   'District 7', 10.7340, 106.7218, 25, 3);

INSERT OR IGNORE INTO virtual_brands (
    brand_id, brand_name, assigned_hub_id, cuisine_type, brand_description, is_archived, archived_at
) VALUES
    ('BR-001', 'Saigon Pho House',    'HUB-001', 'Vietnamese Noodles',       'Signature beef pho and slow-simmered broth bowls.', 0, NULL),
    ('BR-002', 'Banh Mi Saigon Grill','HUB-001', 'Vietnamese Street Food',   'Charcoal-grilled pork and artisanal Saigon banh mi.', 0, NULL),
    ('BR-003', 'Mekong Rice Bowl',    'HUB-002', 'Southern Vietnamese Rice', 'Broken rice and claypot specialties from District 7.', 0, NULL);

INSERT OR IGNORE INTO menu_items (
    item_id, brand_id, item_name, item_description, station_type, item_base_price_vnd, item_state, is_available, is_archived, archived_at
) VALUES
    ('MI-001', 'BR-001', 'Pho Bo Dac Biet',     'Special beef noodle soup with brisket, rare steak, and tendon', 'BROTH',    75000.0, 'AVAILABLE',    1, 0, NULL),
    ('MI-002', 'BR-002', 'Banh Mi Thit Nuong',  'Crispy baguette with lemongrass charcoal-grilled pork',         'GRILL',    45000.0, 'AVAILABLE',    1, 0, NULL),
    ('MI-003', 'BR-001', 'Pho Ga Ta',           'Free-range chicken pho with ginger fish sauce (out-of-stock sample)', 'BROTH', 68000.0, 'OUT_OF_STOCK', 0, 0, NULL),
    ('MI-004', 'BR-003', 'Com Tam Suon Bi Cha', 'Broken rice with grilled pork chop, skin, and egg meatloaf',    'ASSEMBLY', 65000.0, 'AVAILABLE',    1, 0, NULL);

INSERT OR IGNORE INTO cod_reconciliation_snapshots (
    snapshot_id, hub_id, start_date, end_date, total_cod_orders,
    expected_cod_vnd, collected_cod_vnd, remitted_cash_vnd, variance_vnd,
    status, state, is_locked_in_ledger, archived_at
) VALUES
    (
        'SNAP-2026-0001', 'HUB-001', '2026-11-26T00:00:00Z', '2026-11-26T23:59:59Z',
        1, 222500.0, 222500.0, 222500.0, 0.0,
        'RECONCILED', 'ARCHIVED_LEDGER', 1, '2026-11-26T23:59:59Z'
    );
