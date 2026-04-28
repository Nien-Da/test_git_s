import sqlite3 as sq
db="nien.db"
def c_table():
    con=sq.connect(db)
    cursor=con.cursor()
    cursor.execute("""
    create table if not exists students(
    id integer primary key autoincrement,
    name text not null,
    gpa rea   )""")
    con.commit()
    con.close()

def add(name,gpa):
    con=sq.connect(db)
    cursor=con.cursor()
    cursor.execute("insert into students (name,gpa) values (?,?)",(name,gpa))
    con.commit()
    con.close()

def xem(gpa=5.0):
    con=sq.connect(db)
    cursor=con.cursor()
    cursor.execute("select * from students where gpa=?",(gpa,))
    result=cursor.fetchall()
    con.close()
    return result
c_table()
add("Bao", 6.7)
add("Ha", 8.0)

print("Students GPA >= 6.5:", xem())