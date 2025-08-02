"""Tests for the data service module."""
import pytest

from app.services.data_service import DataService
from app.models.schemas import Bank, Branch


class TestDataService:
    """Test cases for DataService class."""

    def test_load_data_success(self, test_csv_file):
        """Test successful data loading."""
        service = DataService()
        service.load_data(test_csv_file)

        assert service.df is not None
        assert len(service.df) == 3  # 3 rows in test data
        assert list(service.df.columns) == [
            'ifsc', 'bank_id', 'branch', 'address',
            'city', 'district', 'state', 'bank_name'
        ]

    def test_load_data_file_not_found(self):
        """Test data loading with non-existent file."""
        service = DataService()

        with pytest.raises(RuntimeError, match="Failed to load data"):
            service.load_data("non_existent_file.csv")

    def test_get_all_banks_without_data(self):
        """Test getting banks without loading data first."""
        service = DataService()

        with pytest.raises(RuntimeError, match="Data not loaded"):
            service.get_all_banks()

    def test_get_all_banks_success(self, loaded_data_service):
        """Test successful retrieval of all banks."""
        banks = loaded_data_service.get_all_banks()

        assert len(banks) == 2  # 2 unique banks in test data
        assert all(isinstance(bank, Bank) for bank in banks)

        # Should be sorted by ID
        assert banks[0].id == 60
        assert banks[0].name == "ABHYUDAYA COOPERATIVE BANK LIMITED"
        assert banks[1].id == 70
        assert banks[1].name == "ANOTHER COOPERATIVE BANK LIMITED"

    def test_get_branch_by_ifsc_without_data(self):
        """Test getting branch without loading data first."""
        service = DataService()

        with pytest.raises(RuntimeError, match="Data not loaded"):
            service.get_branch_by_ifsc("ABHY0065001")

    def test_get_branch_by_ifsc_success(self, loaded_data_service):
        """Test successful retrieval of branch by IFSC."""
        branch = loaded_data_service.get_branch_by_ifsc("ABHY0065001")

        assert branch is not None
        assert isinstance(branch, Branch)
        assert branch.ifsc == "ABHY0065001"
        assert branch.branch == "RTGS-HO"
        assert branch.city == "MUMBAI"
        assert branch.bank.id == 60
        assert branch.bank.name == "ABHYUDAYA COOPERATIVE BANK LIMITED"

    def test_get_branch_by_ifsc_case_insensitive(self, loaded_data_service):
        """Test case-insensitive IFSC search."""
        # Test lowercase
        branch = loaded_data_service.get_branch_by_ifsc("abhy0065001")
        assert branch is not None
        assert branch.ifsc == "ABHY0065001"

        # Test mixed case
        branch = loaded_data_service.get_branch_by_ifsc("AbHy0065001")
        assert branch is not None
        assert branch.ifsc == "ABHY0065001"

    def test_get_branch_by_ifsc_not_found(self, loaded_data_service):
        """Test getting branch with non-existent IFSC."""
        branch = loaded_data_service.get_branch_by_ifsc("NOTFOUND123")
        assert branch is None
