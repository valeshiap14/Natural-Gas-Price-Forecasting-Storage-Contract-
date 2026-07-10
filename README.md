# Natural Gas Price Forecasting & Storage Contract Valuation

## Overview

This project analyzes historical natural gas prices to identify seasonal trends and forecast future prices using Python. The forecasted prices are then used to estimate the value of natural gas storage contracts by considering injection and withdrawal schedules, storage costs, and commodity prices.

The project demonstrates the application of data analysis, time series forecasting, and financial modeling techniques to support commodity trading decisions.

---

## Dataset

The project uses a historical natural gas price dataset containing monthly observations.

| Column   | Description                      |
| -------- | -------------------------------- |
| `Dates`  | Monthly observation dates        |
| `Prices` | Natural gas price for each month |

**Dataset Summary**

* Monthly historical natural gas prices
* 48 observations
* Covers approximately four years of data
* Used for trend analysis, forecasting, and storage contract valuation

---

## Project Objectives

* Explore historical natural gas price trends.
* Identify seasonal market behavior.
* Forecast prices for historical and future dates.
* Build a pricing model for natural gas storage contracts.
* Estimate contract profitability under different trading scenarios.


---

## Features

### Exploratory Data Analysis

* Load and clean historical price data.
* Visualize price movements over time.
* Analyze long-term trends.
* Examine seasonal price fluctuations.

### Price Forecasting

* Estimate prices for historical dates using interpolation.
* Forecast natural gas prices up to one year ahead.
* Predict prices for user-selected dates.

### Storage Contract Valuation

The pricing model considers:

* Injection dates
* Withdrawal dates
* Purchase price
* Selling price
* Storage costs
* Injection costs
* Withdrawal costs
* Storage capacity

The model calculates:

* Total purchase cost
* Total operational costs
* Revenue from gas sales
* Net contract value
* Expected profit or loss

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Datetime
* Time Series Analysis
* Financial Modeling

---

## Example Analysis

The project analyzes historical natural gas prices to identify recurring seasonal patterns and long-term market trends. These insights are used to estimate future prices, which form the basis for valuing storage contracts and assessing potential profitability.

---

## Skills Demonstrated

* Data Cleaning
* Exploratory Data Analysis (EDA)
* Data Visualization
* Time Series Forecasting
* Financial Modeling
* Commodity Price Analysis
* Python Programming
* Quantitative Analysis

  ---

## Future Improvements

* Implement forecasting models such as ARIMA, SARIMA, or Prophet.
* Compare multiple forecasting techniques.
* Incorporate real-time market data.
* Add uncertainty and sensitivity analysis.
* Develop an interactive dashboard for contract valuation.

---

## License

This project was done via forage quatitative research by JPMorgan & Co.

---

This version matches the dataset you uploaded (a single CSV with **Dates** and **Prices**) and is suitable for a GitHub portfolio.
