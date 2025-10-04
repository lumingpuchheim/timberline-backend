import json
import yfinance as yf
import pandas as pd
from http.server import BaseHTTPRequestHandler
import urllib.parse

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            # Parse query parameters
            parsed_path = urllib.parse.urlparse(self.path)
            query_params = urllib.parse.parse_qs(parsed_path.query)
            
            # Get S&P 500 tickers (simplified list - in production you'd want a more comprehensive list)
            sp500_tickers = [
                'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'BRK-B', 'UNH', 'JNJ',
                'V', 'PG', 'JPM', 'MA', 'HD', 'CVX', 'PFE', 'ABBV', 'BAC', 'KO',
                'AVGO', 'PEP', 'TMO', 'COST', 'WMT', 'MRK', 'ABT', 'ACN', 'CRM', 'NFLX',
                'ADBE', 'DHR', 'VZ', 'CMCSA', 'TXN', 'NKE', 'QCOM', 'PM', 'RTX', 'HON',
                'UNP', 'IBM', 'SPGI', 'AMGN', 'LOW', 'CAT', 'GS', 'AXP', 'BKNG', 'SBUX'
            ]
            
            # Calculate RoE for each stock
            roe_data = []
            
            for ticker in sp500_tickers[:20]:  # Limit to first 20 for demo purposes
                try:
                    stock = yf.Ticker(ticker)
                    info = stock.info
                    
                    # Get financial data
                    financials = stock.financials
                    
                    if not financials.empty and 'Net Income' in financials.index:
                        net_income = financials.loc['Net Income'].iloc[0] if len(financials.loc['Net Income']) > 0 else 0
                        shareholders_equity = info.get('totalStockholderEquity', 0)
                        
                        if shareholders_equity and shareholders_equity != 0:
                            roe = (net_income / shareholders_equity) * 100
                            roe_data.append({
                                'ticker': ticker,
                                'company_name': info.get('longName', ticker),
                                'roe': round(roe, 2),
                                'net_income': net_income,
                                'shareholders_equity': shareholders_equity
                            })
                except Exception as e:
                    print(f"Error processing {ticker}: {str(e)}")
                    continue
            
            if not roe_data:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {
                    'error': 'Unable to fetch RoE data for S&P 500 companies',
                    'message': 'Please try again later'
                }
                self.wfile.write(json.dumps(response).encode())
                return
            
            # Calculate average RoE
            roe_values = [company['roe'] for company in roe_data if company['roe'] is not None]
            average_roe = sum(roe_values) / len(roe_values) if roe_values else 0
            
            # Prepare response
            response = {
                'average_roe': round(average_roe, 2),
                'total_companies_analyzed': len(roe_data),
                'companies': roe_data,
                'message': f'Average Return on Equity for {len(roe_data)} S&P 500 companies'
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(response, indent=2).encode())
            
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            error_response = {
                'error': 'Internal server error',
                'message': str(e)
            }
            self.wfile.write(json.dumps(error_response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
