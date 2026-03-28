INSERT INTO Customer (customer_id, name, age, city, annual_income) VALUES
(1, 'Arjun', 25, 'Chennai', 500000.00),
(2, 'Meera', 30, 'Bangalore', 750000.00),
(3, 'Rahul', 28, 'Hyderabad', 620000.00),
(4, 'Anjali', 35, 'Mumbai', 900000.00),
(5, 'Kiran', 40, 'Delhi', 1100000.00);

INSERT INTO Policy (policy_id, policy_type, premium_amount, policy_start_date, policy_end_date, customer_id) VALUES
(101, 'Health', 12000.00, '2023-01-01', '2024-01-01', 1),
(102, 'Life', 15000.00, '2023-02-01', '2025-02-01', 2),
(103, 'Vehicle', 8000.00, '2023-03-01', '2024-03-01', 3),
(104, 'Health', 10000.00, '2023-04-01', '2024-04-01', 4),
(105, 'Life', 20000.00, '2023-05-01', '2026-05-01', 5);

INSERT INTO Claim (claim_id, claim_date, claim_amount, claim_status, policy_id) VALUES
(201, '2023-06-10', 5000.00, 'Approved', 101),
(202, '2023-07-15', 7000.00, 'Pending', 102),
(203, '2023-08-20', 3000.00, 'Rejected', 103),
(204, '2023-09-05', 4500.00, 'Approved', 104),
(205, '2023-10-12', 9000.00, 'Pending', 105);

INSERT INTO Payment (payment_id, payment_date, amount_paid, policy_id) VALUES
(301, '2023-01-10', 12000.00, 101),
(302, '2023-02-15', 15000.00, 102),
(303, '2023-03-20', 8000.00, 103),
(304, '2023-04-25', 10000.00, 104),
(305, '2023-05-30', 20000.00, 105);