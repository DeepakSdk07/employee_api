import pytest
from fastapi.testclient import TestClient
from app.main import app
import random

client = TestClient(app)

# -----------------------------
# Generate token automatically
# -----------------------------
response = client.post("/token")
token = response.json()["access_token"]
headers = {"Authorization": f"Bearer {token}"}

# -----------------------------
# CREATE EMPLOYEE
# -----------------------------
email = f"testuser{random.randint(1, 10000)}@example.com"

response = client.post(
    "/api/employees/",
    headers=headers,
    json={
        "name": "Test User",
        "email": email,
        "department": "HR",
        "role": "Analyst"
    }
)
assert response.status_code == 201
data = response.json()
assert data["name"] == "Test User"
assert data["email"] == email   # ← use the variable, not fixed string

# -----------------------------
# CREATE DUPLICATE EMAIL (400)
# -----------------------------
def test_create_duplicate_email():
    response = client.post(
        "/api/employees/",
        headers=headers,
        json={
            "name": "Test User2",
            "email": "testuser@example.com"  # same email
        }
    )
    assert response.status_code == 400

# -----------------------------
# LIST EMPLOYEES
# -----------------------------
def test_list_employees():
    response = client.get("/api/employees/", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# -----------------------------
# GET INVALID EMPLOYEE (404)
# -----------------------------
def test_get_invalid_employee():
    response = client.get("/api/employees/9999", headers=headers)
    assert response.status_code == 404

# -----------------------------
# UPDATE EMPLOYEE
# -----------------------------
def test_update_employee():
    # Generate unique email for this test
    email = f"updateuser{random.randint(1, 10000)}@example.com"

    # First create employee
    create = client.post(
        "/api/employees/",
        headers=headers,
        json={"name": "Update User", "email": email}
    )

    # Make sure creation succeeded
    assert create.status_code == 201
    emp_id = create.json()["id"]  # Now this exists

    # Update role
    response = client.put(
        f"/api/employees/{emp_id}",
        headers=headers,
        json={"role": "Manager"}
    )
    assert response.status_code == 200
    assert response.json()["role"] == "Manager"

# -----------------------------
# DELETE EMPLOYEE
# -----------------------------
def test_delete_employee():
    # First create employee
    create = client.post(
        "/api/employees/",
        headers=headers,
        json={"name": "Delete User", "email": "deleteuser@example.com"}
    )
    emp_id = create.json()["id"]
    # Delete employee
    response = client.delete(f"/api/employees/{emp_id}", headers=headers)
    assert response.status_code == 204
