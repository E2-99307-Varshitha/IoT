create database if not exists fitness_tracker;
use fitness_tracker;
create table if not exists users(id int auto_increment primary key, name varchar(100) not null, age int not null, city varchar(100) not null, steps int not null, pulse int not null, spo2 float not null, temperature float not null);
