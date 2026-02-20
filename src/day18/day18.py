import sqlite3
import pandas as pd

# Step 1: Create connection
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Step 2: Create interns table
cursor.execute('''
CREATE TABLE interns (
    intern_id INTEGER PRIMARY KEY,
    intern_name TEXT,
    track TEXT
)
''')

# Step 3: Insert data into interns
cursor.executemany('''
INSERT INTO interns (intern_id, intern_name, track)
VALUES (?, ?, ?)
''', [
    (1, 'Eman', 'Data Science'),
    (2, 'Rahul', 'Web Development'),
    (3, 'Sneha', 'Data Science'),
    (4, 'Amit', 'Cyber Security')
])

# Step 4: Create mentors table
cursor.execute('''
CREATE TABLE mentors (
    mentor_id INTEGER PRIMARY KEY,
    mentor_name TEXT,
    track TEXT
)
''')

# Step 5: Insert data into mentors
cursor.executemany('''
INSERT INTO mentors (mentor_id, mentor_name, track)
VALUES (?, ?, ?)
''', [
    (101, 'Dr. Sharma', 'Data Science'),
    (102, 'Mr. Verma', 'Web Development'),
    (103, 'Ms. Iyer', 'Cyber Security')
])

# Step 6: INNER JOIN query
query = '''
SELECT 
    i.intern_name,
    i.track,
    m.mentor_name
FROM interns i
INNER JOIN mentors m
ON i.track = m.track;
'''

# Step 7: Load into Pandas DataFrame
df = pd.read_sql_query(query, conn)

# Step 8: Print output
print("\nJoined Data:\n")
print(df)

# Close connection
conn.close()

import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect("mydatabase.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Table created successfully!")
