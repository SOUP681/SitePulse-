# SitePulse 
https://sitepulse-production-8af608c3.up.railway.app/

## Project Overview

**SitePulse** is a Python-based micro project designed to monitor the availability and response time of multiple websites.

It identifies whether a website is **UP, DOWN, or returning an HTTP ERROR**. The monitoring results are stored in a MySQL database and CSV file, and displayed through an interactive Streamlit dashboard.

## Objectives

- Monitor the availability of multiple websites.
- Measure website response time in milliseconds.
- Identify website downtime and HTTP errors.
- Store monitoring records in MySQL and CSV.
- Visualize monitoring results through charts and tables.

## Technologies Used

- **Python** – Implements the website monitoring logic.
- **Requests** – Sends HTTP requests to check website availability.
- **MySQL** – Stores website monitoring records.
- **MySQL Connector** – Connects Python with MySQL.
- **Streamlit** – Creates the interactive dashboard.
- **Pandas** – Handles and processes monitoring data.
- **Plotly** – Creates interactive charts and visualizations.
- **CSV** – Stores monitoring records in a file.

## Project Features

- Automatically checks the availability of multiple websites.
- Measures website response time in milliseconds.
- Identifies UP, DOWN, and HTTP ERROR statuses.
- Stores monitoring results in CSV and MySQL.
- Displays monitoring records through an interactive dashboard.
- Shows website status distribution using a pie chart.
- Displays response time comparisons using a bar chart.
- Calculates and displays website-wise uptime percentages.

## Project Structure

```text
SitePulse/
│
├── websites.py
├── monitor.py
├── auto_monitor.py
├── database.py
├── dashboard.py
├── website_data.csv
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SitePulse
```

### 2. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 3. Configure MySQL

- Install and start MySQL Server.
- Create a database named `website_monitor`.
- Create the `website_checks` table.
- Configure your MySQL connection details in the Python database connection file.
- Use environment variables or Streamlit Secrets to manage database credentials securely when deploying.

### 4. Start Automatic Monitoring

Open a terminal and run:

```bash
python auto_monitor.py
```

The monitoring script checks the configured websites periodically and stores the results in CSV and MySQL.

### 5. Start the Streamlit Dashboard

Open another terminal and run:

```bash
python -m streamlit run dashboard.py
```

### 6. Open the Dashboard

Open the following URL in your browser:

```text
http://localhost:8501
```

## Expected Output

The Streamlit dashboard displays:

- Total website checks.
- Number of UP and DOWN websites.
- Website uptime percentage.
- Average response time.
- HTTP error information.
- Website status distribution pie chart.
- Response time bar chart.
- Website-wise uptime percentage table.

## Deployment

The dashboard can be deployed using **Streamlit Community Cloud**.

For cloud deployment:
- Upload the project files to a GitHub repository.
- Configure the required Python libraries using `requirements.txt`.
- Select `dashboard.py` as the main application file.
- Configure a cloud-accessible MySQL database if the deployed dashboard requires database connectivity.
- Store database credentials securely using Streamlit Secrets.

**Note:** A local MySQL database running on your computer is not directly accessible to a deployed Streamlit application.

## Conclusion

SitePulse demonstrates how Python, MySQL, and Streamlit can be integrated to monitor website availability, measure response time, store monitoring records, and visualize website performance through an interactive dashboard.

## Author

**Sourabh U Patil**  
B.Tech – Information Technology (Data Analytics)
