# My Fullstack Python App

This project is a full-stack application built with Python for the backend and React for the frontend. It utilizes FastAPI for the backend framework and is designed to be containerized using Docker and orchestrated with Kubernetes.

## Project Structure

```
my-fullstack-python-app
├── backend
│   ├── app
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api
│   │   │   ├── __init__.py
│   │   │   ├── routes.py
│   │   │   └── dependencies.py
│   │   ├── core
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   ├── models
│   │   │   └── models.py
│   │   ├── schemas
│   │   │   └── schemas.py
│   │   ├── db
│   │   │   ├── session.py
│   │   │   └── base.py
│   │   └── tests
│   │       └── test_api.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── alembic
│       ├── env.py
│       └── versions
├── frontend
│   ├── package.json
│   ├── src
│   │   ├── index.jsx
│   │   ├── App.jsx
│   │   └── components
│   │       └── Header.jsx
│   └── public
│       └── index.html
├── db
│   ├── init.sql
│   └── migrations
│       └── README
├── docker-compose.yml
├── k8s
│   ├── backend-deployment.yaml
│   ├── frontend-deployment.yaml
│   └── services.yaml
├── scripts
│   ├── start.sh
│   └── deploy.sh
├── .env.example
├── README.md
└── tests
    ├── integration
    │   └── test_end_to_end.py
    └── e2e
        └── README
```

## Backend

The backend is built using FastAPI and includes:

- **API Routes**: Defined in `backend/app/api/routes.py`.
- **Database Models**: Defined in `backend/app/models/models.py`.
- **Pydantic Schemas**: For data validation in `backend/app/schemas/schemas.py`.
- **Database Management**: Handled in `backend/app/db/session.py` and `backend/app/db/base.py`.

### Requirements

To install the backend dependencies, run:

```
pip install -r backend/requirements.txt
```

### Running the Backend

You can run the backend using Docker:

```
docker build -t my-backend backend/
docker run -p 8000:8000 my-backend
```

## Frontend

The frontend is built using React. It includes:

- **Main Application**: Defined in `frontend/src/App.jsx`.
- **Entry Point**: `frontend/src/index.jsx` initializes the application.
- **Components**: Reusable components are located in `frontend/src/components`.

### Requirements

To install the frontend dependencies, navigate to the `frontend` directory and run:

```
npm install
```

### Running the Frontend

You can start the frontend application with:

```
npm start
```

## Database

The database is initialized using the SQL commands in `db/init.sql`. Migrations are managed with Alembic.

## Deployment

Deployment can be managed using the provided Kubernetes configurations in the `k8s` directory. Use the following command to apply the configurations:

```
kubectl apply -f k8s/
```

## Environment Variables

An example of the required environment variables can be found in `.env.example`. Make sure to create a `.env` file with the necessary configurations.

## Testing

Unit tests for the backend can be found in `backend/app/tests/test_api.py`. Integration tests are located in `tests/integration/test_end_to_end.py`.

## License

This project is licensed under the MIT License.# apex-planet-python
