import sqlite3
conn=sqlite3.connect("sqlite1.db")
data=conn.execute("SELECT * FROM student ")
print("STUDENT ID","STUDENT NAME","STUDENT CLASS","STUDENT EMAIL")
for n in data:
    print(n[0]," " ,n[1]," ", n[2],"  " ,n[3])


data=conn.execute("SELECT * FROM student where st_name='RAM'")
for n in data:
    print(n[0]," " ,n[1]," ", n[2],"  " ,n[3])    
