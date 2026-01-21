# Weapon Warehouse System

FastAPI backend that accepts CSV uploads, processes weapon data with pandas, and stores it in MySQL.

## Project Structure
```
weapon-warehouse-system/
├── app/
│   ├── main.py              # FastAPI application
│   ├── db.py                # Database connection and table creation
│   ├── models.py            # Risk level calculation logic
│   └── requirements.txt     # Python dependencies
├── Dockerfile               # Docker image for API
├── .dockerignore
├── .gitignore
├── commands.txt             # Deployment commands
├── README.md
└── k8s/
    ├── api-deployment.yaml      # API Deployment (2 replicas)
    ├── api-service.yaml         # API Service
    ├── mysql-statefulset.yaml   # MySQL StatefulSet (2 replicas)
    └── mysql-service.yaml       # MySQL Service
```

## CSV Format
Expected columns:
- weapon_id (string)
- weapon_name (string)
- weapon_type (string)
- range_km (int)
- weight_kg (float)
- manufacturer (string or null)
- origin_country (string)
- storage_location (string)
- year_estimated (int)

## Processing Logic
1. Calculates risk_level based on range_km:
   - low: ≤ 20 km
   - medium: 21-100 km
   - high: 101-300 km
   - extreme: > 300 km
2. Replaces missing manufacturer values with "Unknown"
3. Inserts all records into MySQL

## API Endpoint
- **POST /upload**: Upload CSV file via multipart/form-data

## Response Format
```json
{
  "status": "success",
  "inserted_records": 10
}
```

## Deployment
See `commands.txt` for deployment instructions.
