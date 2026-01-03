import yfinance as yf
import pandas as pd
import numpy as np

data = yf.download("AAPL",period="3y")
print(data.head())
print(data.describe())
print(data.isnull().sum())

data.columns = ["closing price","highest price","lowest price","opening price","volume sold"]


#return = (Today Price - Yesterday Price) / Yesterday Price

data["returns"] = (data["closing price"] - data["closing price"].shift(1)) / data["closing price"].shift(1)

#calculating volatility
data["7d-volatility"] = data["returns"].rolling(7).std() #calculates how far away the returns are from the mean over a 7 day period
data["14d-volatility"] = data["returns"].rolling(14).std()



#calculating range
data["range"] = (data["highest price"] - data["lowest price"])/data["closing price"]

#Finding trend
data["7d-trend_avg"] = data["closing price"].rolling(7).mean()
data["14d-tren_avg"] = data["closing price"].rolling(14).mean()
data["trend strength"] = data["7d-trend_avg"] - data["14d-tren_avg"]

data = data.dropna()
print(data.head(50))
data.info()





