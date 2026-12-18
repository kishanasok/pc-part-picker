CREATE DATABASE adminlogin;

USE adminlogin;

CREATE TABLE login (
    username VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL
);

INSERT INTO login (username, password)
VALUES ('admin', 'CHANGE_THIS_PASSWORD');