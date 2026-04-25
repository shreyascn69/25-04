# create database if not exists college;

# use college;
# DROP TABLE IF EXISTS teacher;

# create table teacher(
# id int,
# name varchar(50),
# subject varchar(60),
# salary int
# );

# insert into teacher (id,name,subject,salary) values
# (23, "ajay", "math", 50000 ),
# (47, "bharat", "english", 60000),
# (18, "chetan", "chemistry", 45000),
# (9, "divya", "physics", 75000);

# alter table teacher
# change column salary ctc varchar(60);
# alter table teacher
# add column city varchar(70) default "Gurgan";

# update teacher
# set ctc = ctc + (0.25) * ctc;


# -- delete from student
# -- where age >21;

# -- alter table student
# -- add column country varchar(20) default "INDIA";

# -- alter table student
# -- drop column country;
 
# alter table teacher
# drop column ctc;

# select * from teacher

# -- where salary > 55000;