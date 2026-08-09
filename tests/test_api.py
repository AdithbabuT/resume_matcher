"""Unit and integration tests for Resume Analyzer API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.jd_parser import validate_job_description, JDValidationError
from app.services.llm_service import extract_resume_info, extract_jd_info


@pytest.fixture
def client():
    return TestClient(app)


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API is running"}


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_validate_jd_success():
    jd = "We are seeking a senior machine learning engineer with deep expertise in Python, PyTorch, Docker, and distributed model training."
    validated = validate_job_description(jd)
    assert validated == jd


def test_validate_jd_too_short():
    with pytest.raises(JDValidationError):
        validate_job_description("Short text")


def test_extract_resume_info():
    res = extract_resume_info("Adith Babu - Machine Learning Engineer with 3 years experience.")
    assert res["status"] == "extracted"
    assert res["character_count"] > 0
