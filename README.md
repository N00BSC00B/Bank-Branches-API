# Bank Branches REST API

A FastAPI-based REST API for querying bank branch information from a CSV dataset.

## Live Demo

The API is deployed and accessible at: **http://67.220.85.157:6572**

- **API Documentation**: http://67.220.85.157:6572/docs
- **Alternative Documentation**: http://67.220.85.157:6572/redoc

## Assignment Completion

**Time taken**: Approximately 6-8 hours including development, testing, and documentation.

## Problem-Solving Approach

### Challenge

Create a high-performance REST API to serve bank branch data from a large CSV file (127K+ records) with minimal latency and proper error handling.

### Solution Strategy

1. **In-Memory Data Loading**: Load the entire CSV dataset into memory at startup using Pandas DataFrame for sub-millisecond query times
2. **Modular Architecture**: Implemented layered design with clear separation between API routes, business logic, and data models
3. **Performance Optimization**: All queries operate on in-memory data, eliminating disk I/O during request processing
4. **Comprehensive Testing**: Built with pytest for reliability and edge case coverage

### Technical Implementation

**Architecture**: Layered design with clear separation of concerns

```
├── app/
│   ├── api/v1/          # HTTP endpoints (FastAPI routers)
│   ├── models/          # Data schemas (Pydantic)
│   └── services/        # Business logic (DataService)
├── tests/               # Comprehensive test suite
└── main.py             # FastAPI application
```

**Key Features**:

- **FastAPI Framework**: Modern, fast web framework with automatic API documentation
- **Case-insensitive IFSC search**: Handles various input formats
- **Comprehensive error handling**: Proper HTTP status codes and user-friendly messages
- **Data validation**: Pydantic models ensure response integrity
- **Production-ready**: Modular structure, logging, and health checks

## API Endpoints

### Get All Banks

```
GET /api/v1/api/banks/
```

Returns list of all unique banks with ID and name.

### Get Branch by IFSC

```
GET /api/v1/api/branches/{ifsc}
```

Returns complete branch details by IFSC code (case-insensitive).

**Example Response**:

```json
{
  "ifsc": "ABHY0065001",
  "branch": "RTGS-HO",
  "address": "ABHYUDAYA BANK BLDG., B.NO.71, NEHRU NAGAR, KURLA (E), MUMBAI-400024",
  "city": "MUMBAI",
  "district": "GREATER MUMBAI",
  "state": "MAHARASHTRA",
  "bank": {
    "id": 60,
    "name": "ABHYUDAYA COOPERATIVE BANK LIMITED"
  }
}
```

## Local Development

### Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

### Installation

```bash
pip install -r requirements.txt
```

### Running Locally

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 6419
```

### Running Tests

```bash
pytest
```

## Technology Stack

- **FastAPI**: Web framework
- **Pandas**: Data processing and in-memory operations
- **Pydantic**: Data validation and serialization
- **Pytest**: Testing framework
- **Uvicorn**: ASGI server
