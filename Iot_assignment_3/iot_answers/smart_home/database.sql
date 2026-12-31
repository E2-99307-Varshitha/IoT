create database if not exists smart_home;
use smart_home;
create table if not exists sensor_data(id int auto_increment primary key, sensor varchar(20), value float, recorded_at timestamp default current_timestamp);
