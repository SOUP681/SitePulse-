# Website Uptime and Performance Monitor

## Project Overview
The Website Uptime and Performance Monitor is a Python-based micro project that checks the availability and response time of multiple websites.

It identifies whether a website is UP, DOWN, or returning an HTTP ERROR. The monitoring results are stored in a MySQL database and displayed through an interactive Streamlit dashboard.

##  Objectives
- Monitor website availability.
- Measure website response time.
- Identify website downtime and HTTP errors.
- Store monitoring records in MySQL.
- Display monitoring results using charts and tables.

## Technologies Used
- **Python** – Website monitoring logic.
- **Requests** – Sending HTTP requests.
- **MySQL** – Storing monitoring records.
- **MySQL Connector** – Connecting Python with MySQL.
- **Streamlit** – Creating the dashboard.
- **Pandas** – Data handling.
- **Plotly** – Data visualization.
- **CSV** – Storing monitoring data.

## Project Features
- Checks multiple websites automatically.
- Measures response time in milliseconds.
- Identifies UP, DOWN, and HTTP ERROR statuses.
- Stores results in CSV and MySQL.
- Displays website monitoring data in a dashboard.
- Shows pie charts, bar charts, and website-wise uptime percentages.

## Project Structure
```text
Website_Uptime_Monitor/
│
├── websites.py
├── monitor.py
├── auto_monitor.py
├── database.py
├── dashboard.py
└── website_data.csv
```

##  How to Run the Project

### 1. Install Required Libraries
```bash
pip install requests mysql-connector-python streamlit pandas plotly
```

If using automatic dashboard refresh:
```bash
pip install streamlit-autorefresh
```

### 2. Configure MySQL
- Create a database named `website_monitor`.
- Create the `website_checks` table.
- Update your MySQL password in the Python database connection files.

### 3. Start Automatic Monitoring
```bash
python auto_monitor.py
```

### 4. Start the Dashboard
Open another terminal and run:
```bash
python -m streamlit run dashboard.py
```

### 5. Open in Browser
```text
http://localhost:8501
```

## Expected Output
The dashboard displays:
- Total website checks
- UP and DOWN counts
- Uptime percentage
- Average response time
- HTTP errors
- Website status distribution pie chart
- Response time bar chart
- Website-wise uptime table

## 🎓 Conclusion
This project demonstrates how Python, MySQL, and Streamlit can be used together to monitor website availability, measure performance, store monitoring data, and visualize results through an interactive dashboard.

## 👨‍💻 Author
**Sourabh U Patil**  
B.Tech – Information Technology (Data Analytics)
