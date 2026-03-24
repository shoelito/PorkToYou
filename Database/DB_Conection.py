from motor.motor_asyncio import AsyncIOMotorClient

# Configuración de la base de datos
MONGO_DETAILS = "mongodb+srv://joelquesada2004_db_user:EEfClz94a63elDt3@clustertest.tohdx3b.mongodb.net/?appName=Clustertest"
client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.porktoyou
coleccion = database.products

