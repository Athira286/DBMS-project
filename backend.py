import mysql.connector

def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password", 
        database="your_database"    
    )
    return connection

def add_customer(customer_id, name, age, city, annual_income):
    connection = connect_db()
    cursor = connection.cursor()
    query = "INSERT INTO Customer (customer_id, name, age, city, income) VALUES (%s, %s, %s, %s, %s)"
    values = (customer_id, name, age, city, annual_income)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()

def add_policy(policy_id, policy_type, premium_amount, policy_start_date, policy_end_date, customer_id):
    connection = connect_db()
    cursor = connection.cursor()
    query = "INSERT INTO Policy (policy_id, policy_type, premium, start_date, end_date, customer_id) VALUES (%s, %s, %s, %s, %s, %s)"
    values = (policy_id, policy_type, premium_amount, policy_start_date, policy_end_date, customer_id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()

def add_claim(claim_id, claim_date, claim_amount, claim_status, policy_id):
    connection = connect_db()
    cursor = connection.cursor()
    query = "INSERT INTO Claim (claim_id, claim_date, claim_amount, status, policy_id) VALUES (%s, %s, %s, %s, %s)"
    values = (claim_id, claim_date, claim_amount, claim_status, policy_id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()

def add_payment(payment_id, payment_date, amount_paid, policy_id):
    connection = connect_db()
    cursor = connection.cursor()
    query = "INSERT INTO Payment (payment_id, payment_date, amount_paid, policy_id) VALUES (%s, %s, %s, %s)"
    values = (payment_id, payment_date, amount_paid, policy_id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()

def get_risk_analysis():
    connection = connect_db()
    cursor = connection.cursor()
    query = """
    SELECT p.policy_id,
           SUM(c.claim_amount) AS total_claim,
           SUM(py.amount_paid) AS total_premium
    FROM Policy p
    LEFT JOIN Claim c ON p.policy_id = c.policy_id
    JOIN Payment py ON p.policy_id = py.policy_id
    GROUP BY p.policy_id;
    """
    cursor.execute(query)
    data = cursor.fetchall()
    result = []
    for row in data:
        policy_id = row[0]
        total_claim = row[1] if row[1] is not None else 0
        total_premium = row[2]
        if total_premium == 0:
            risk = "No Data"
        else:
            ratio = total_claim / total_premium
            if ratio > 1:
                risk = "High Risk"
            elif ratio == 1:
                risk = "Medium Risk"
            else:
                risk = "Low Risk"
        result.append((policy_id, total_claim, total_premium, risk))
    cursor.close()
    connection.close()
    return result