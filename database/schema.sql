CREATE DATABASE dragondb;

USE dragondb;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    warrior_id VARCHAR(100),
    passcode VARCHAR(100)
);

CREATE TABLE dragon_details (
    id INT AUTO_INCREMENT PRIMARY KEY,
    dragon_name VARCHAR(100),
    fire_power VARCHAR(100),
    kingdom VARCHAR(100)
);
