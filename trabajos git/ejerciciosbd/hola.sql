CREATE DATABASE mibase;
USE mibase;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

INSERT INTO users (name) VALUES ('Ana'), ('Luis'), ('Carla');