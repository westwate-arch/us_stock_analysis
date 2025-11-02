import yfinance as yf
data = yf.download("AAPL", period="1y")
data.to_csv("AAPL.csv")
print("AAPL 데이터 저장 완료")

