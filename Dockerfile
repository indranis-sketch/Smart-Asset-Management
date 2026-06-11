FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY backend/requirements.txt backend/
RUN pip install --no-cache-dir -r backend/requirements.txt

# Copy ML service dependencies (if any) and models
COPY ml_service/demand_forecast_model.pkl ml_service/
COPY ml_service/asset_mapping.pkl ml_service/

# Copy backend code
COPY backend/ backend/

# Copy frontend static files
COPY frontend/ frontend/

WORKDIR /app/backend

# Expose port
EXPOSE 8000

# Start server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
