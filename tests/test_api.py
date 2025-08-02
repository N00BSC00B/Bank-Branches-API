"""Tests for API endpoints."""


class TestBanksAPI:
    """Test cases for banks API endpoints."""

    def test_get_all_banks_success(self, client, loaded_data_service):
        """Test successful retrieval of all banks."""
        response = client.get("/api/v1/api/banks/")

        assert response.status_code == 200
        banks = response.json()

        assert len(banks) == 2
        assert banks[0]["id"] == 60
        assert banks[0]["name"] == "ABHYUDAYA COOPERATIVE BANK LIMITED"
        assert banks[1]["id"] == 70
        assert banks[1]["name"] == "ANOTHER COOPERATIVE BANK LIMITED"

    def test_get_all_banks_response_schema(self, client, loaded_data_service):
        """Test that banks response matches expected schema."""
        response = client.get("/api/v1/api/banks/")

        assert response.status_code == 200
        banks = response.json()

        for bank in banks:
            assert "id" in bank
            assert "name" in bank
            assert isinstance(bank["id"], int)
            assert isinstance(bank["name"], str)


class TestBranchesAPI:
    """Test cases for branches API endpoints."""

    def test_get_branch_by_ifsc_success(self, client, loaded_data_service):
        """Test successful retrieval of branch by IFSC."""
        response = client.get("/api/v1/api/branches/ABHY0065001")

        assert response.status_code == 200
        branch = response.json()

        assert branch["ifsc"] == "ABHY0065001"
        assert branch["branch"] == "RTGS-HO"
        assert branch["city"] == "MUMBAI"
        assert branch["district"] == "GREATER MUMBAI"
        assert branch["state"] == "MAHARASHTRA"
        assert branch["bank"]["id"] == 60
        assert branch["bank"]["name"] == "ABHYUDAYA COOPERATIVE BANK LIMITED"

    def test_get_branch_by_ifsc_case_insensitive(self, client, loaded_data_service):
        """Test case-insensitive IFSC search."""
        # Test lowercase
        response = client.get("/api/v1/api/branches/abhy0065001")
        assert response.status_code == 200
        assert response.json()["ifsc"] == "ABHY0065001"

        # Test mixed case
        response = client.get("/api/v1/api/branches/AbHy0065001")
        assert response.status_code == 200
        assert response.json()["ifsc"] == "ABHY0065001"

    def test_get_branch_by_ifsc_not_found(self, client, loaded_data_service):
        """Test 404 response for non-existent IFSC."""
        response = client.get("/api/v1/api/branches/NOTFOUND123")

        assert response.status_code == 404
        error = response.json()
        assert "detail" in error
        assert "NOTFOUND123" in error["detail"]

    def test_get_branch_response_schema(self, client, loaded_data_service):
        """Test that branch response matches expected schema."""
        response = client.get("/api/v1/api/branches/ABHY0065001")

        assert response.status_code == 200
        branch = response.json()

        # Check all required fields are present
        required_fields = ["ifsc", "branch", "address", "city", "district", "state", "bank"]
        for field in required_fields:
            assert field in branch

        # Check bank nested object
        bank = branch["bank"]
        assert "id" in bank
        assert "name" in bank
        assert isinstance(bank["id"], int)
        assert isinstance(bank["name"], str)


class TestRootEndpoints:
    """Test cases for root endpoints."""

    def test_root_endpoint(self, client):
        """Test root endpoint."""
        response = client.get("/")

        assert response.status_code == 200
        data = response.json()

        assert "message" in data
        assert "version" in data
        assert "docs" in data
        assert "redoc" in data

    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get("/health")

        assert response.status_code == 200
        data = response.json()

        assert data["status"] == "healthy"
