import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_create_application(client):
    response = client.post(
        "/api/v1/applications",
        json={
            "company_name": "Test Company",
            "job_title": "Software Engineer",
            "location": "San Francisco",
            "status": "Applied",
            "date_applied": "2024-01-15"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["company_name"] == "Test Company"
    assert data["job_title"] == "Software Engineer"
    assert "id" in data

def test_get_applications(client):
    client.post(
        "/api/v1/applications",
        json={
            "company_name": "Test Company",
            "job_title": "Software Engineer",
            "status": "Applied"
        }
    )
    
    response = client.get("/api/v1/applications")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0

def test_get_application_by_id(client):
    create_response = client.post(
        "/api/v1/applications",
        json={
            "company_name": "Test Company",
            "job_title": "Software Engineer",
            "status": "Applied"
        }
    )
    application_id = create_response.json()["id"]
    
    response = client.get(f"/api/v1/applications/{application_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == application_id

def test_update_application(client):
    create_response = client.post(
        "/api/v1/applications",
        json={
            "company_name": "Test Company",
            "job_title": "Software Engineer",
            "status": "Applied"
        }
    )
    application_id = create_response.json()["id"]
    
    response = client.put(
        f"/api/v1/applications/{application_id}",
        json={"status": "Interview"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Interview"

def test_delete_application(client):
    create_response = client.post(
        "/api/v1/applications",
        json={
            "company_name": "Test Company",
            "job_title": "Software Engineer",
            "status": "Applied"
        }
    )
    application_id = create_response.json()["id"]
    
    response = client.delete(f"/api/v1/applications/{application_id}")
    assert response.status_code == 204

def test_dashboard_stats(client):
    client.post(
        "/api/v1/applications",
        json={
            "company_name": "Test Company",
            "job_title": "Software Engineer",
            "status": "Applied"
        }
    )
    
    response = client.get("/api/v1/dashboard/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_applications" in data
    assert "applications_this_month" in data
