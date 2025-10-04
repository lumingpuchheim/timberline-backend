# Python Vercel Serverless Functions

This project contains Python serverless functions deployed on Vercel.

## Functions

### `/api/average_roe`
Returns the average Return on Equity (RoE) for S&P 500 companies.

**Endpoint:** `GET /api/average_roe`

**Response:**
```json
{
  "average_roe": 15.23,
  "total_companies_analyzed": 20,
  "companies": [
    {
      "ticker": "AAPL",
      "company_name": "Apple Inc.",
      "roe": 18.45,
      "net_income": 123456789,
      "shareholders_equity": 678901234
    }
  ],
  "message": "Average Return on Equity for 20 S&P 500 companies"
}
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Deploy to Vercel:
```bash
vercel --prod
```

## Local Development

You can test the functions locally using Vercel CLI:
```bash
vercel dev
```

## Dependencies

- `yfinance`: For fetching stock data
- `pandas`: For data manipulation
- `requests`: For HTTP requests
- `numpy`: For numerical operations
