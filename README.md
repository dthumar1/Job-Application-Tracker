# Job Application Tracker

A comprehensive full-stack web application for tracking job applications throughout the hiring process. Built with React, TypeScript, Python, FastAPI, PostgreSQL, and Docker.

## 📋 Project Purpose

The Job Application Tracker helps job seekers organize and manage their job applications efficiently. It provides a centralized dashboard to track application status, interview dates, salary information, and notes for each opportunity.

## 🏗️ Architecture

This application follows a modern full-stack architecture:

- **Frontend**: React + TypeScript with Vite for fast development
- **Backend**: FastAPI with Python for high-performance REST APIs
- **Database**: PostgreSQL for reliable data persistence
- **ORM**: SQLAlchemy for database operations
- **Containerization**: Docker and Docker Compose for easy deployment
- **Testing**: Pytest for backend testing

### Project Structure

```
job-application-tracker/
├── backend/
│   ├── app/
│   │   ├── api/          # REST API endpoints
│   │   ├── core/         # Configuration and logging
│   │   ├── database/     # Database connection and session
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas for validation
│   │   ├── services/     # Business logic layer
│   │   └── tests/        # Backend tests
│   ├── alembic/          # Database migrations
│   ├── requirements.txt  # Python dependencies
│   └── alembic.ini       # Alembic configuration
├── frontend/
│   ├── src/
│   │   ├── components/   # Reusable React components
│   │   ├── pages/        # Page components
│   │   ├── services/     # API service layer
│   │   ├── types/        # TypeScript type definitions
│   │   ├── App.tsx       # Main app component
│   │   └── main.tsx      # Entry point
│   ├── package.json      # Node dependencies
│   ├── vite.config.ts    # Vite configuration
│   └── tailwind.config.js # Tailwind CSS configuration
├── docker-compose.yml    # Docker services configuration
├── Dockerfile            # Backend Docker configuration
├── nginx.conf            # Nginx configuration
├── .env.example          # Environment variables template
└── .gitignore            # Git ignore rules
```

## 🛠️ Technologies

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Tailwind CSS** - Utility-first CSS framework
- **Lucide React** - Icon library
- **date-fns** - Date manipulation

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **Alembic** - Database migration tool
- **Uvicorn** - ASGI server
- **Pytest** - Testing framework

### Infrastructure
- **PostgreSQL** - Relational database
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **Nginx** - Web server and reverse proxy

## 🚀 Setup

### Prerequisites

- **Docker** and **Docker Compose** installed
- **Node.js** (v18 or higher) and npm (for local development)
- **Python** (v3.11 or higher) (for local development)
- **PostgreSQL** (for local development without Docker)

### Environment Variables

Create a `.env` file in the root directory based on `.env.example`:

```bash
cp .env.example .env
```

Update the following variables as needed:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/job_tracker
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 🏃 Running Locally

### Using Docker (Recommended)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/dthumar1/Job-Application-Tracker.git
   cd Job-Application-Tracker
   ```

2. **Start all services**:
   ```bash
   docker-compose up --build
   ```

3. **Access the application**:
   - Frontend: http://localhost
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

4. **Stop the services**:
   ```bash
   docker-compose down
   ```

### Manual Setup (Development)

#### Backend Setup

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database**:
   - Ensure PostgreSQL is running
   - Create a database named `job_tracker`
   - Update `DATABASE_URL` in `.env` file

5. **Run database migrations**:
   ```bash
   alembic upgrade head
   ```

6. **Start the FastAPI server**:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Navigate to the frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm run dev
   ```

4. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000

## 📡 API Endpoints

### Job Applications

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/applications` | Get all applications with optional filters |
| GET | `/api/v1/applications/{id}` | Get a specific application by ID |
| POST | `/api/v1/applications` | Create a new application |
| PUT | `/api/v1/applications/{id}` | Update an existing application |
| DELETE | `/api/v1/applications/{id}` | Delete an application |

### Dashboard

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/dashboard/stats` | Get dashboard statistics |

### Query Parameters (for GET /api/v1/applications)

- `skip`: Number of records to skip (default: 0)
- `limit`: Maximum number of records to return (default: 100)
- `query`: Search across company name, job title, and notes
- `company`: Filter by company name
- `status`: Filter by application status
- `location`: Filter by location
- `sort_by`: Sort field (date_applied, company_name, status, created_at)
- `sort_order`: Sort order (asc, desc)

## 🧪 Testing

### Backend Tests

Run the backend test suite:

```bash
cd backend
pytest
```

Run with coverage:

```bash
pytest --cov=app --cov-report=html
```

## 📊 Features

### Application Management
- ✅ Add new job applications
- ✅ Edit existing applications
- ✅ Delete applications
- ✅ Search applications by keyword
- ✅ Filter by company name
- ✅ Filter by status
- ✅ Filter by location
- ✅ Sort by application date
- ✅ Add notes to applications
- ✅ Track interview dates
- ✅ Track salary ranges

### Dashboard Statistics
- ✅ Total applications count
- ✅ Applications this month
- ✅ Number of interviews scheduled
- ✅ Number of offers received
- ✅ Number of rejections
- ✅ Applications breakdown by status

### Application Status Options
- Interested
- Applied
- Recruiter Screen
- Interview
- Technical Interview
- Final Interview
- Offer
- Rejected
- Withdrawn

## 📸 Screenshots

### Dashboard View
The dashboard provides an overview of your job search progress with key statistics and status breakdown.

### Applications List
View all your job applications in a clean, organized list with filtering and search capabilities.

### Application Form
Add or edit applications with a comprehensive form including all relevant fields.

### Application Card
Each application is displayed as a card with key information, status badges, and quick action buttons.

## 🔒 Security Considerations

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive configuration
- Implement authentication and authorization for production use
- Enable HTTPS in production
- Regularly update dependencies

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

## 🙏 Acknowledgments

- Built with modern web technologies
- Inspired by the need for better job application tracking tools
