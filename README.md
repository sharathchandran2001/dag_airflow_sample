# Fraud Airflow Project

A simple Airflow DAG to run multiple DB queries for fraud detection checks.

---

## 1️⃣ Setup Python Virtual Environment

### Windows
```powershell
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt



### Mac

python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt


###  Initialize Airflow
airflow db init

### Create Airflow User
airflow users create \
  --username admin \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com \
  --password admin

Start Airflow Webserver
airflow webserver --port 8080

another teminal
airflow scheduler


You will see logs printing DB query results or errors.

##  Run the DAG
Open http://localhost:8080

Trigger fraud_db_queries_dag from the UI


