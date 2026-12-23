import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='PASSWORDD232',
)
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS comp_sci_students")
cursor.execute("USE comp_sci_students")
cursor.execute("CREATE TABLE IF NOT EXISTS linear_algebra (name VARCHAR(50), marks INT)")

print("Type 'done' when you're done entering the marks")
while True:
    name = input("Enter student name: ").strip()
    if name.lower() == "done":
        break

    try:
        marks = int(input(f"Enter student marks for {name}: "))
    except ValueError:
        print("Marks must be a number. try again!")
        continue

    cursor.execute("INSERT INTO linear_algebra VALUES (%s, %s)", (name, marks))
    conn.commit()
    print(f"Saved {name}-{marks} to the database")

cursor.execute("SELECT * FROM linear_algebra")
rows = cursor.fetchall()
conn.close()

df = pd.DataFrame(rows, columns=["Name", "Marks"])
print("\n---FROM MYSQL---")
print(df)
print("Average: ", df["Marks"].mean())
print("Highest: ", df["Marks"].max())
print("Lowest: ", df["Marks"].min())

plt.bar(df["Name"], df["Marks"], color="black")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Average Marks over Time")
plt.ylim(0, 100)
plt.show()
