#!/bin/bash

# Deploy the application using Docker Compose

# Build and start the containers
docker-compose up --build -d

# Wait for the backend to be ready
echo "Waiting for the backend to be ready..."
sleep 10

# Run database migrations
echo "Running database migrations..."
docker-compose exec backend alembic upgrade head

# Display the status of the services
docker-compose ps

echo "Deployment completed successfully!"