CREATE DATABASE companydb;

USE companydb;

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullname VARCHAR(100),
    department VARCHAR(100),
    salary INT
);

DESC employees;


SELECT * FROM employees;