import sqlite3
conn=sqlite3.connect("sqlite.db")
ins='''
    insert student (st_name,st_class,st_email) VALUES ('RAM','12th',"ambujp863@gmail.com")
'''
conn.execute(ins)
conn.commit()
conn.close()