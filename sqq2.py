import sqlite3
conn=sqlite3.connect("sqlite1.db")
ins='''
    insert into student (st_name,st_class,st_email) VALUES 
        ('1','AmbujP','Btech',"ambujp863@gmail.com")
'''
conn.execute(ins)
conn.commit()
conn.close()