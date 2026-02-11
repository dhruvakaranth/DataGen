from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from ai_core.entrypoint.rest.v1.connector_controller import connectorRouter

app = FastAPI(
    title="Data Generation Service",
    description="API for generating synthetic data using AI models.",
    version="1.0.0",
)

app.include_router(
    connectorRouter,
    prefix="/api/v1/connectors",
    tags=["Connectors"],
)

