import sqlite3
conn=sqlite3.connect("sqlite1.db")
conn.execute('''
update student set st_name='ram1' where st_id=1

''')
conn.commit()
conn.close()