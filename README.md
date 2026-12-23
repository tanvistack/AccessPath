
# AccessPath — Accessibility-Aware Navigation and Community Mobility Platform

## 📌 About the Project

AccessPath is an accessibility-aware navigation and community mobility platform designed to help users find suitable routes according to their accessibility requirements.

The system considers different road conditions and accessibility barriers to suggest safer and more convenient routes.

## 🎯 Objectives

- Provide accessibility-aware route suggestions.
- Identify barriers such as stairs, steep roads, uneven surfaces, and blocked paths.
- Suggest alternative accessible routes.
- Allow users to submit community accessibility reports.
- Improve navigation for people with different mobility requirements.

## ✨ Features

- User Registration and Login
- Accessibility-Based Route Planning
- Shortest Path Calculation using Dijkstra's Algorithm
- MinHeap Data Structure
- Alternative Accessible Route Suggestions
- Community Reporting System
- User Profile Management
- Real-World Route Integration

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework |
| HTML | Webpage structure |
| CSS | Styling and design |
| JavaScript | Frontend functionality |
| SQLite | Database management |
| OpenRouteService API | Real-world route generation |
| Leaflet | Interactive maps |
| OpenStreetMap | Map data |

## 🧠 Data Structures and Algorithms

- Graph – Represents locations and route segments.
- Dijkstra's Algorithm – Finds the shortest accessible paths.
- MinHeap – Efficiently manages route selection.
- Accessibility Cost Model – Assigns costs to different accessibility barriers.
- Path Reconstruction – Reconstructs the selected routes.

## 📂 Project Structure

```text
AccessPath/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│
├── app.py
├── db_manager.py
├── schema.sql
├── seed_data.sql
├── requirements.txt
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/AccessPath.git
```

### 2. Navigate to the Project Directory

```bash
cd AccessPath
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file and add your OpenRouteService API key:

```env
ORS_API_KEY=your_api_key_here
```

### 5. Initialize the Database

Run the database initialization process using the project's database setup code.

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

---

## 📌 Important Project Files

- [Application Code](app.py)
- [Database Schema](schema.sql)
- [Database Manager](db_manager.py)
- [Requirements](requirements.txt)
- [Output of AccessPath](output.pdf)
  
---

## 👩‍💻 Author

Tanvi  
BCA (AI & Data Science) Student  
Learning AI, ML, Data Science ,DL,GenAI  

---


## 🌍 Project Goal

The goal of AccessPath is to make navigation more accessible and inclusive by considering the different mobility requirements of users and providing suitable route alternatives.

## 📄 License

This project is developed for academic and educational purposes.

