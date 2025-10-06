# FastAPI Demo Project

A full-stack web application built with FastAPI (backend) and React (frontend), featuring CRUD operations for product management with PostgreSQL database integration.

## Features

- ✅ FastAPI REST API with automatic documentation
- ✅ PostgreSQL database integration with SQLAlchemy ORM
- ✅ CRUD operations for product management
- ✅ CORS middleware for frontend integration
- ✅ React frontend with modern UI
- ✅ Virtual environment setup

## Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Relational database
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation using Python type annotations

### Frontend
- **React** - JavaScript library for building user interfaces
- **Node.js** - JavaScript runtime environment

## Project Structure

```
FastAPI-Demo/
├── main.py              # FastAPI application entry point
├── models.py            # Pydantic models
├── database.py          # Database configuration
├── database_models.py   # SQLAlchemy database models
├── myenv/              # Python virtual environment
├── frontend/           # React frontend application
│   ├── src/
│   ├── public/
│   └── package.json
└── requirements.txt    # Python dependencies
```

## Setup Instructions

### Prerequisites
- Python 3.12+
- PostgreSQL
- Node.js and npm

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd FastAPI-Demo
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv myenv
   
   # On Windows
   .\myenv\Scripts\activate.bat
   
   # On macOS/Linux
   source myenv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary
   ```

4. **Configure PostgreSQL**
   - Update database credentials in `database.py`
   - Ensure PostgreSQL is running on port 5433

5. **Run the FastAPI server**
   ```bash
   uvicorn main:app --reload
   ```
   
   The API will be available at: http://localhost:8000
   
   **API Documentation**: http://localhost:8000/docs

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the React development server**
   ```bash
   npm start
   ```
   
   The frontend will be available at: http://localhost:3000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/products` | Get all products |
| GET | `/products/{id}` | Get product by ID |
| POST | `/products` | Create new product |
| PUT | `/products` | Update existing product |
| DELETE | `/products` | Delete product |

## Environment Variables

Make sure to configure the following in your `database.py`:
- Database URL with correct credentials
- PostgreSQL host, port, username, and password

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.