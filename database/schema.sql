CREATE DATABASE IF NOT EXISTS pebts_db;
USE pebts_db;

CREATE TABLE IF NOT EXISTS Users (
    userId CHAR(36) PRIMARY KEY,
    firstName VARCHAR(50),
    loginId VARCHAR(50) UNIQUE,
    mobileNumber VARCHAR(15) UNIQUE,
    email VARCHAR(100) UNIQUE,
    status TINYINT(1) DEFAULT 0,
    isHistory TINYINT(1) DEFAULT 0
);