from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import router as users_router

# Initialize the FastAPI application
app = FastAPI(
    title="FastAPI MongoDB CRUD",
    description="A practice API for interview preparation.",
    version="1.0.0"
)

# Set up CORS (Cross-Origin Resource Sharing)
# This is crucial when connecting a frontend (like React or Angular) to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend's actual URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the routing from our routes.py file
app.include_router(users_router)

# A simple root endpoint to verify the server is running
@app.get("/", tags=["Health Check"])
async def root():
    return {"message": "Welcome to the FastAPI MongoDB Practice API! Go to /docs to see the Swagger UI."}