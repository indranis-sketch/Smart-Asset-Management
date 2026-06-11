# Smart Asset Management and Resource Allocation Platform

## Project Overview
This project is a full-stack Smart Asset Management and Resource Allocation Platform built for the Cult Open Projects 2026. It enables organizations to efficiently manage shared resources, track inventory, and handle booking workflows. The platform incorporates a dedicated AI/ML service that uses historical booking data to forecast future asset demand.

## Technology Stack
- **Frontend:** Vanilla JavaScript, HTML5, CSS3 (Glassmorphism design, Inter font).
- **Backend API:** Python, FastAPI, SQLAlchemy, JWT Authentication.
- **AI/ML Service:** Python, scikit-learn (Random Forest Regressor), pandas, joblib.
- **Database:** SQLite.
- **Deployment:** Docker & Docker Compose.

## Setup Instructions

### Prerequisites
- Python 3.11+
- Docker and docker-compose (optional, for containerized deployment)

### Running Locally without Docker
1. **Navigate to the ML Service**
   ```bash
   cd ml_service
   pip install -r requirements.txt
   python generate_data.py
   python demand_forecast.py
   ```
2. **Navigate to the Backend**
   ```bash
   cd ../backend
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```
3. Open `http://localhost:8000` in your browser. The backend serves the frontend statically!

### Running with Docker
```bash
docker-compose up --build
```
Navigate to `http://localhost:8000`.

## Feature List
- **User Authentication:** Secure JWT-based registration and login.
- **Role-Based Access Control:** Separate views and permissions for `user` and `admin`.
- **Inventory Management:** Admins can add and manage assets.
- **Asset Discovery & Booking:** Users can browse the inventory and place booking requests.
- **Approval Workflow:** Admins can Approve, Reject, and Mark assets as Returned.
- **AI Demand Forecasting:** Admins can view predictive demand for assets based on the built-in Machine Learning model.
