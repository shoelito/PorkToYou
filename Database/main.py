from fastapi import FastAPI, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient

app = FastAPI(title="PorkToYou API")


# Configuración de la base de datos
MONGO_DETAILS = "mongodb+srv://joelquesada2004_db_user:EEfClz94a63elDt3@clustertest.tohdx3b.mongodb.net/?appName=Clustertest"
client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.porktoyou
coleccion = database.products



@app.get("/")
async def root():
    return {"mensaje": "¡FastAPI está funcionando!"}

@app.get("/test-db")
async def test_db():
    try:
        await client.admin.command('ping')
        return {"status": "ok", "mensaje": "¡Conexión a MongoDB exitosa!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error conectando a la BD: {str(e)}")