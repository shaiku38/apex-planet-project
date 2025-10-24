#!/bin/bash

# Navigate to the backend directory and start the FastAPI application
cd backend/app
uvicorn main:app --host 0.0.0.0 --port 8000 --reload &

# Navigate to the frontend directory and start the React application
cd ../../frontend
npm install
npm start &

# Wait for both applications to start
wait