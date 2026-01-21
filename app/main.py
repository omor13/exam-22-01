from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import pandas as pd
from io import BytesIO
from db import get_db_connection, create_table_if_not_exists

app = FastAPI()

@app.on_event("startup")
def startup_event():
    create_table_if_not_exists()

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    if not file:
        return JSONResponse(content={"status": "error", "message": "No file provided"}, status_code=400)
    
    # contents = file.file.read()
    # data = BytesIO(contents)
    # df = pd.read_csv(data)
    # data.close()
    # file.file.close()
    # file_contents = file.file.read()
    df = pd.read_csv(file.file)
    file.file.close()
    # csv_data = io.BytesIO(file_contents)
    # df = pd.read_csv(csv_data)
    
    for index, row in df.iterrows():
        range_km = row["range_km"]
        if range_km <= 20:
            risk_level = "low"
        elif range_km <= 100:
            risk_level = "medium"
        elif range_km <= 300:
            risk_level = "high"
        else:
            risk_level = "extreme"
        
        df.at[index, "risk_level"] = risk_level
    
    df["manufacturer"] = df["manufacturer"].fillna("Unknown")
    
    connection = get_db_connection()
    cursor = connection.cursor()
    
    inserted_count = 0
    for index, row in df.iterrows():
        weapon_id = row["weapon_id"]
        weapon_name = row["weapon_name"]
        weapon_type = row["weapon_type"]
        range_km = int(row["range_km"])
        weight_kg = float(row["weight_kg"])
        manufacturer = row["manufacturer"]
        origin_country = row["origin_country"]
        storage_location = row["storage_location"]
        year_estimated = int(row["year_estimated"])
        risk_level = row["risk_level"]
        
        insert_sql = """
        INSERT INTO weapons (weapon_id, weapon_name, weapon_type, range_km, weight_kg, 
                           manufacturer, origin_country, storage_location, year_estimated, risk_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(insert_sql, (weapon_id, weapon_name, weapon_type, range_km, weight_kg, 
                                    manufacturer, origin_country, storage_location, year_estimated, risk_level))
        inserted_count += 1
    
    connection.commit()
    cursor.close()
    connection.close()
    
    return JSONResponse(content={
        "status": "success",
        "inserted_records": inserted_count
    })
