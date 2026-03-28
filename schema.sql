CREATE TABLE Customer (customer_id INT PRIMARY KEY, name VARCHAR(100), age INT, city VARCHAR(100), annual_income DECIMAL(10,2));

CREATE TABLE Policy (policy_id INT PRIMARY KEY, policy_type VARCHAR(100), premium_amount DECIMAL(10,2), policy_start_date DATE, policy_end_date DATE, customer_id INT, FOREIGN KEY (customer_id) REFERENCES Customer(customer_id));

CREATE TABLE Claim (claim_id INT PRIMARY KEY, claim_date DATE, claim_amount DECIMAL(10,2), claim_status VARCHAR(50), policy_id INT, FOREIGN KEY (policy_id) REFERENCES Policy(policy_id));

CREATE TABLE Payment (payment_id INT PRIMARY KEY, payment_date DATE, amount_paid DECIMAL(10,2), policy_id INT, FOREIGN KEY (policy_id) REFERENCES Policy(policy_id));
