import psycopg2
import time

# Wait for Postgres to start
time.sleep(5)

try:
    # Connect to PostgreSQL
    conn = psycopg2.connect(
        host="my-postgres",
        database="mydb",
        user="user",
        password="pass"
    )
    print("✅ Connected to the database!")

    cur = conn.cursor()

    # 1️⃣ Create a table (if it doesn't exist)
    cur.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT)")
    conn.commit()
    print("📌 Table 'users' is ready.")

    # 2️⃣ Insert one row
    cur.execute("INSERT INTO users (name) VALUES ('Govardhan') RETURNING id")
    inserted_id = cur.fetchone()[0]
    conn.commit()
    print(f"📝 Inserted row with id = {inserted_id}")

    # 3️⃣ Select and print all rows
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    print("📊 Current rows in 'users':")
    for row in rows:
        print(row)

    conn.close()

except Exception as e:
    print("❌ Connection or query failed:", e)

