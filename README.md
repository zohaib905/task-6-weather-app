🌦️ Live Weather Fetcher & Storage Service

A complete FastAPI backend service that fetches live weather from the OpenWeather API, stores it in PostgreSQL, and exposes multiple endpoints to access real-time and historical weather data.

This service also includes an auto-scheduler that fetches weather every 30 minutes and stores it in the database automatically.

🚀 Features
✔ Fetch Live Weather

Fetch latest weather information directly from OpenWeather.

✔ Save to PostgreSQL

Every live fetch is stored in your PostgreSQL database.

✔ REST APIs

The project provides 3 main endpoints:

Endpoint	Description
/weather/live	Fetches live weather from OpenWeather API and stores it in the database
/weather/latest	Returns the most recently saved weather record
/weather/history	Returns all past weather records with pagination
✔ Auto Scheduler (Every 30 Minutes)

The system automatically saves the latest weather data every 30 minutes using APScheduler.

📦 Tech Stack

FastAPI

PostgreSQL

SQLAlchemy ORM

Pydantic v2

APScheduler

Uvicorn

📁 Project Structure
weather-service/
│── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── database.py
│   ├── openweather_client.py
│   ├── config.py
│── venv/
│── requirements.txt
│── README.md

🔧 Environment Variables (.env)

Create a .env file inside weather-service/app folder:

OPENWEATHER_API_KEY=your_api_key
WEATHER_CITY=Karachi
POSTGRES_USER=postgres
POSTGRES_PASSWORD=mydatabase
POSTGRES_DB=postgres
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

▶ How to Run the Project
1️⃣ Activate Virtual Environment
cd weather-service
.\venv\Scripts\Activate.ps1

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Start the FastAPI Server
uvicorn app.main:app --reload

4️⃣ View API Docs

Open in browser:

http://127.0.0.1:8000/docs

🕒 Auto Weather Update (Scheduler)

The scheduler automatically runs every 30 minutes.

If the scheduler is active, you see this in terminal:

🚀 Starting APScheduler...
⏳ Scheduler running...
✅ Weather auto-updated by scheduler.


You can also verify updates by checking PostgreSQL. New rows will be inserted automatically.

📡 API Endpoints Detail
1️⃣ /weather/live

Fetches live weather

Stores into PostgreSQL

Returns saved object

2️⃣ /weather/latest

Returns the most recent saved weather record

Shows last auto-updated or manually fetched record

3️⃣ /weather/history?page=1&page_size=20

Returns history from database

Supports pagination

📝 Author

Zohaib Ahmad
FastAPI Backend Developer | MERN Stack | Full-Stack Engineer