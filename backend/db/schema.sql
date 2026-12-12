CREATE TABLE users (

	user_id serial primary key not null,
	email_id text unique not null,
	address text not null
);

CREATE Table orders (
	order_id serial primary key not null,
	user_id int references users(user_id) not null,
	total_amount decimal (12,2) not null,
	order_date timestamp not null
);

CREATE Table order_items (
	item_id serial primary key not null,
	order_id int references orders(order_id) not null,
	product_id int references products(product_id) not null,
	item_price decimal (12,2) not null,
	item_quantity int not null,
	item_total_price decimal (12,2) not null
);

CREATE TABLE support_cases (
	case_id serial PRIMARY KEY,
	order_id int NOT NULL REFERENCES orders(order_id),
	item_id int NOT NULL REFERENCES order_items(item_id),
	outcome text NOT NULL CHECK (outcome IN ('resolved', 'return_approved', 'return_denied', 'unresolved')),
	decided_by text NOT NULL CHECK (decided_by IN ('agent', 'code', 'manager')),
	reason text,
	misuse_type text CHECK (misuse_type IN ('liquid_damage', 'physical_damage', 'unauthorized_repair')),
	evidence text,
	cited_section_id int,
	cited_heading text,
	created_at timestamp NOT NULL DEFAULT now()
);