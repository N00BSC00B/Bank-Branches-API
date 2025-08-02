"""Data service for handling bank and branch data operations."""
import pandas as pd
from typing import List, Optional

from app.models.schemas import Bank, Branch


class DataService:
    """Service class for managing bank and branch data."""

    def __init__(self):
        """Initialize the data service."""
        self.df: Optional[pd.DataFrame] = None

    def load_data(self, csv_path: str) -> None:
        """Load data from CSV file into memory.

        Args:
            csv_path: Path to the CSV file containing bank branch data.
        """
        try:
            self.df = pd.read_csv(csv_path)
            print(f"Successfully loaded {len(self.df)} bank branches into memory.")
        except Exception as e:
            raise RuntimeError(f"Failed to load data from {csv_path}: {str(e)}")

    def get_all_banks(self) -> List[Bank]:
        """Get all unique banks from the dataset.

        Returns:
            List of Bank objects with unique bank IDs and names.
        """
        if self.df is None:
            raise RuntimeError("Data not loaded. Call load_data() first.")

        # Get unique banks by bank_id and bank_name
        unique_banks = self.df[['bank_id', 'bank_name']].drop_duplicates()

        banks = []
        for _, row in unique_banks.iterrows():
            banks.append(Bank(id=int(row['bank_id']), name=row['bank_name']))

        # Sort by bank ID for consistent output
        banks.sort(key=lambda x: x.id)
        return banks

    def get_branch_by_ifsc(self, ifsc: str) -> Optional[Branch]:
        """Get branch details by IFSC code (case-insensitive).

        Args:
            ifsc: IFSC code to search for.

        Returns:
            Branch object if found, None otherwise.
        """
        if self.df is None:
            raise RuntimeError("Data not loaded. Call load_data() first.")

        # Case-insensitive search
        branch_data = self.df[self.df['ifsc'].str.upper() == ifsc.upper()]

        if branch_data.empty:
            return None

        # Get the first (and should be only) match
        row = branch_data.iloc[0]

        bank = Bank(id=int(row['bank_id']), name=row['bank_name'])

        branch = Branch(
            ifsc=row['ifsc'],
            branch=row['branch'],
            address=row['address'],
            city=row['city'],
            district=row['district'],
            state=row['state'],
            bank=bank
        )

        return branch


# Global instance of the data service
data_service = DataService()
