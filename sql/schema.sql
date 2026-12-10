CREATE TABLE IF NOT EXISTS sales (
    record_id INTEGER PRIMARY KEY,
    sale_date DATE NOT NULL,
    region TEXT NOT NULL,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10, 2) NOT NULL CHECK (unit_price > 0),
    revenue NUMERIC(12, 2) NOT NULL CHECK (revenue >= 0)
);
