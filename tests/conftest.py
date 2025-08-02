"""Test configuration and fixtures."""
import pytest
from fastapi.testclient import TestClient
import tempfile

from main import app
from app.services.data_service import data_service


@pytest.fixture
def test_csv_data():
    """Sample CSV data for testing."""
    return """ifsc,bank_id,branch,address,city,district,state,bank_name
ABHY0065001,60,RTGS-HO,"ABHYUDAYA BANK BLDG., B.NO.71, NEHRU NAGAR, KURLA (E), MUMBAI-400024",MUMBAI,GREATER MUMBAI,MAHARASHTRA,ABHYUDAYA COOPERATIVE BANK LIMITED
ABHY0065002,60,ABHYUDAYA NAGAR,"ABHYUDAYA EDUCATION SOCIETY, OPP. BLDG. NO. 18, ABHYUDAYA NAGAR, KALACHOWKY, MUMBAI - 400033",MUMBAI,GREATER MUMBAI,MAHARASHTRA,ABHYUDAYA COOPERATIVE BANK LIMITED
ACBL0123456,70,TEST BRANCH,"TEST ADDRESS, TEST CITY",TESTCITY,TEST DISTRICT,TEST STATE,ANOTHER COOPERATIVE BANK LIMITED"""


@pytest.fixture
def test_csv_file(test_csv_data):
    """Create a temporary CSV file for testing."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(test_csv_data)
        return f.name


@pytest.fixture
def client():
    """Test client fixture."""
    return TestClient(app)


@pytest.fixture
def loaded_data_service(test_csv_file):
    """Data service with test data loaded."""
    # Save original data
    original_df = data_service.df

    # Load test data
    data_service.load_data(test_csv_file)

    yield data_service

    # Restore original data
    data_service.df = original_df
