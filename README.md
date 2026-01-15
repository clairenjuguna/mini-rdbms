Mini-RDBMS

A simple Python relational database management system with a Flask web interface.

Supports basic SQL commands: CREATE TABLE, INSERT, SELECT, DELETE, and enforces PRIMARY & UNIQUE constraints.

Features

Python-based RDBMS engine

Interactive REPL mode

CRUD operations

PRIMARY & UNIQUE key support

Optional JOIN support

Web interface using Flask

JSON output for SELECT queries

Installation

Clone the repository:

git clone https://github.com/clairenjuguna/mini-rdbms.git
cd mini-rdbms


Create and activate a virtual environment:

python -m venv venv
venv\Scripts\activate   # Windows

Install dependencies:

pip install flask

Usage
REPL Mode

Run the Python REPL:python main.py


Type SQL commands directly:

CREATE TABLE users (id INT PRIMARY, name TEXT);
INSERT INTO users VALUES (1, 'Alice');
INSERT INTO users VALUES (2, 'Bob');
SELECT * FROM users;
DELETE FROM users WHERE id = 1;

Web Interface

Run the Flask web app:

python -m web.app


Open your browser at:

http://127.0.0.1:5000


Type SQL commands in the web console, for example:

CREATE TABLE users (id INT PRIMARY, name TEXT);
INSERT INTO users VALUES (1, 'Alice');
SELECT * FROM users;
DELETE FROM users WHERE id = 1;
