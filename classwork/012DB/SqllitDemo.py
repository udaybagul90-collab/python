import sqlite3

con = sqlite3.connect("mydb.db")

# stable = "create table student(id int primary key, name varchar(20), email varchar(20))"

# stable = "insert into student values(1,'uday','uday@gmail.com')"
# stable = "insert into student values(2,'sudhir','sudhir@gmail.com')"
# stable = "insert into student values(3,'vinay','vinay@gmail.com')"

# stable = "delete from student where id = 3"


stable = "update student set name = 'uday bagul', email = 'udaybagul@gmail.com' where id=1"

con.execute(stable)
con.commit()

q = "select * from student"

data = con.execute(q).fetchall()
for i in data:
    print(i)