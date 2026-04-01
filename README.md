# 🎬 Movie Search CLI

A command‑line application for searching movies using MySQL and MongoDB.  
The tool provides fast keyword and genre search, logging of search statistics, and a clean paginated interface inspired by streaming platforms.

---

## 📁 Project Structure

project/
│── main.py
│── pagination.py
│── ui_style.py
│── log.py
│── mysql_connector.py
│── mongodb_connector.py
│── .env
│── search/
│     ├── search_keyword.py
│     ├── search_genre.py
│── README.md


---

## 🔐 Environment Variables (.env)

The application uses a `.env` file to store sensitive configuration values such as:

- MySQL credentials  
- MongoDB connection string  
- Hostnames, ports, database names  

Example structure (values omitted for security):

MYSQL_HOST=
MYSQL_USER=
MYSQL_PASSWORD=
MYSQL_DATABASE=

MONGO_URI=
MONGO_DB=
MONGO_COLLECTION=


The `.env` file **must not be committed to version control**.

---

## 🧩 Components Overview

### **main.py**
Entry point of the application.  
Handles menu navigation and routes user actions to search modules.

### **search/**
Contains search logic:
- `search_keyword.py` — search movies by title keyword  
- `search_genre.py` — search movies by genre  

Each module:
- queries MySQL  
- displays results with pagination  
- logs search activity to MongoDB  

### **pagination.py**
Reusable pagination helper.  
Handles user input (`+`, `-`, `back`) and returns updated offset.

### **ui_style.py**
Defines CLI styling:
- colors  
- bold text  
- headers  
- separators  

### **mysql_connector.py**
Loads MySQL configuration from `.env` and creates a connection.

### **mongodb_connector.py**
Loads MongoDB configuration from `.env` and initializes the collection.

### **log.py**
Writes search statistics to MongoDB:
- search type  
- parameters  
- timestamp  
- counter increment  

---

## 🗄️ Databases

### **MySQL**
Stores movie data (`film`, `genre`, etc.).  
Used for all search queries.

### **MongoDB**
Stores search logs:
- keyword searches  
- genre searches  
- counters  
- timestamps  

Used for the "Top Searches" feature.

---

## ▶️ Running the Application

1. Install dependencies: pip install -r requirements.txt or pip3 install -r requirements.txt (on Mac OS)
2. Create `.env` file with your database credentials.
3. Run: python main.py or python3 main.py (on Mac OS)

---

## 🔍 Features

- Keyword search  
- Genre search  
- Paginated results  
- Clean CLI interface  
- Search logging (MongoDB)  
- "Top Searches" ranking  
- UI formatting  

---

## 📌 Requirements

- Python 3.10+
- MySQL server
- MongoDB server

---

## 📄 License
This project is for personal use and learning purposes.



