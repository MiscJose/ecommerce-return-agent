-- Retrieval support for the electronics support agent.
-- Runs only on a fresh database (docker-entrypoint-initdb.d).

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE products (
	product_id serial PRIMARY KEY,
	name text UNIQUE NOT NULL,
	price decimal(12,2) NOT NULL,
	manual_file text NOT NULL
);

-- Filled by the indexing script, not by seed SQL.
-- No vector index: the table is tiny, so exact search is enough.
CREATE TABLE manual_sections (
	section_id serial PRIMARY KEY,
	product_id int NOT NULL REFERENCES products(product_id),
	file text NOT NULL,
	heading text NOT NULL,
	content text NOT NULL,
	embedding vector(1536) NOT NULL,
	UNIQUE (product_id, heading)
);

INSERT INTO products (name, price, manual_file) VALUES
('Wireless earbuds',            89.00, 'wireless_earbuds.md'),
('Bluetooth speaker',          129.00, 'bluetooth_speaker.md'),
('Smartwatch',                 249.00, 'smartwatch.md'),
('Noise-cancelling headphones', 349.00, 'headphones.md'),
('Tablet',                     429.00, 'tablet.md'),
('Robot vacuum',               549.00, 'robot_vacuum.md');
