import sqlite3

# query datbase Return All records
def showAll():
    conn = sqlite3.connect('customer.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT rowid, * FROM customers")
    items = cursor.fetchall()
    
    for item in items:
        print(item)

    conn.commit()
    conn.close()
    
def addRecord(first,last,email):
    conn = sqlite3.connect('customer.db')
    cursor = conn.cursor()
    
    cursor.execute("INSERT INTO customers VALUES (? ,? ,? )",(first,last,email))
    conn.commit()
    conn.close()
    
def addRecords(list):
    conn = sqlite3.connect('customer.db')
    cursor = conn.cursor()
    
    cursor.executemany("INSERT INTO customers VALUES (? ,? ,? )",(list))
    conn.commit()
    conn.close()
    
def deleteRecord(id):
    conn = sqlite3.connect('customer.db')
    cursor = conn.cursor()
    
    cursor.execute("DELETE from customers WHERE rowid = (?)", id)
    conn.commit()
    conn.close()
    
def emailLookup(email):
    conn = sqlite3.connect('customer.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT rowid, * from customers WHERE email = (?)",(email,))
    
    items = cursor.fetchall()
    
    for item in items:
        print(item)
    conn.commit()
    conn.close()
    
    
    
    