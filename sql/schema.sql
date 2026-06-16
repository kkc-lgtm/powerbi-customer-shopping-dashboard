DROP TABLE IF EXISTS customer_shopping;

CREATE TABLE customer_shopping (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    age INTEGER NOT NULL,
    age_band TEXT NOT NULL,
    gender TEXT NOT NULL,
    item TEXT NOT NULL,
    category TEXT NOT NULL,
    purchase_amount NUMERIC(10, 2) NOT NULL,
    location TEXT NOT NULL,
    size TEXT NOT NULL,
    color TEXT NOT NULL,
    season TEXT NOT NULL,
    review_rating NUMERIC(3, 1) NOT NULL,
    review_rating_missing BOOLEAN NOT NULL,
    subscription_status BOOLEAN NOT NULL,
    shipping_type TEXT NOT NULL,
    discount_applied BOOLEAN NOT NULL,
    promo_code_used BOOLEAN NOT NULL,
    has_discount_or_promo BOOLEAN NOT NULL,
    previous_purchases INTEGER NOT NULL,
    repeat_segment TEXT NOT NULL,
    payment_method TEXT NOT NULL,
    purchase_frequency TEXT NOT NULL
);

CREATE INDEX idx_customer_shopping_category ON customer_shopping(category);
CREATE INDEX idx_customer_shopping_location ON customer_shopping(location);
CREATE INDEX idx_customer_shopping_season ON customer_shopping(season);
CREATE INDEX idx_customer_shopping_repeat_segment ON customer_shopping(repeat_segment);
