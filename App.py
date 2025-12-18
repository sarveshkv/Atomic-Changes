import requests
import streamlit as st
import pandas as pd
import numpy as np
import sqlite3
import plotly.graph_objs as go
import os
import datetime as dt
from prophet import Prophet
from pmdarima import auto_arima
from streamlit_option_menu import option_menu
from matplotlib import pyplot as plt


st.title("ATOMIC CHANGES")

# CSS style definitions for the menu items
menu_styles = {
    "nav-link": {
        "font-size": "15px",
        "text-align": "left",
        "margin": "0px",
        "--hover-color": "#0088a9",
    },
    "nav-link-selected": {"background-color": "#0088a9"},
}

# Create the option menu with custom styles
selected3 = option_menu(None, ["Home", "Dashboard", "Service", "About"],
                        icons=['house', 'columns-gap', 'person-plus-fill', 'file-earmark-person'],
                        menu_icon="cast", orientation="horizontal", styles=menu_styles)

if selected3=="Home":

    symbol_to_name = {
        "MSFT": "Microsoft Corporation",
        "AAPL": "Apple Inc.",
        "GOOGL": "Alphabet Inc",
        "AMZN": "Amazon.com Inc.",
        "TSLA": "Tesla, Inc.",
        "FB": "Meta Platforms, Inc.",
        "JPM": "JPMorgan Chase & Co.",
        "V": "Visa Inc.",
        "DIS": "The Walt Disney Company",
        "NFLX": "Netflix, Inc.",
        "PYPL": "PayPal Holdings, Inc.",
        "NVDA": "NVIDIA Corporation",
        "GS": "The Goldman Sachs Group, Inc.",
        "CSCO": "Cisco Systems, Inc.",
        "ADBE": "Adobe Inc.",
        "IBM": "International Business Machines Corporation",
        "T": "AT&T Inc.",
        "PG": "Procter & Gamble Co.",
        "KO": "The Coca-Cola Company",
        "PEP": "PepsiCo, Inc.",
        # Add more symbols and company names as needed
    }

    # List of symbols (keys from the dictionary)
    symbols = list(symbol_to_name.keys())
    # Dropdown for selecting the stock symbol
    symbol = st.selectbox("Select a stock symbol:", symbols, format_func=lambda symbol: symbol_to_name[symbol])

    # Custom CSS for changing the color of the selectbox after selection
    st.markdown(
        f"""
        <style>
        .st-eb select option:checked {{
            background-color: #0088a9;
            color: #ffffff;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

    if symbol:
        url = "https://alpha-vantage.p.rapidapi.com/query"
        querystring = {
            "function": "TIME_SERIES_DAILY",
            "symbol": symbol,
            "datatype": "json",
            "output_size": "compact"
        }
        headers = {
            "X-RapidAPI-Key": os.getenv("RAPIDAPI_KEY"),
            "X-RapidAPI-Host": "alpha-vantage.p.rapidapi.com"

        }

        response = requests.get(url, headers=headers, params=querystring)

        if response.status_code == 200:
            data = response.json()
            if 'Time Series (Daily)' in data:
                time_series_data = data['Time Series (Daily)']
                df = pd.DataFrame.from_dict(time_series_data, orient='index')
                df = df.rename(columns={
                    '1. open': 'Open',
                    '2. high': 'High',
                    '3. low': 'Low',
                    '4. close': 'Close',
                    '5. volume': 'Volume'
                })
                df.index = pd.to_datetime(df.index)

                # Display the data table
                st.write("Stock Data:")
                st.dataframe(df)

                # Line chart with custom width and height
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=df.index, y=df['Close'], mode='lines'))
                fig.update_layout(title='Stock Price Chart', xaxis_title='Date', yaxis_title='Close Price')
                st.plotly_chart(fig, width=1100, height=650)

            else:
                st.warning("No data available for the selected symbol.")
        else:
            st.error(f"Error fetching data. Status code: {response.status_code}")
if selected3=="Dashboard":
    

    # Upload CSV file
    csv_file = st.file_uploader("Upload a CSV file", type=["csv"])

    # Establish SQLite database connection
    conn = sqlite3.connect('stock_data.db')
    cursor = conn.cursor()

    # Read and store data from CSV file to SQLite database
    if csv_file is not None:
        df = pd.read_csv(csv_file)

        # Display the DataFrame
        st.write("Uploaded Data:")
        st.dataframe(df)

        # Store the data in an SQLite database
        table_name = "stock_data"
        df.to_sql(table_name, conn, if_exists='replace', index=False)
        st.write("Data stored in the database:", table_name)

    # Close the database connection
    conn.close()

    # Establish SQLite database connection again
    conn = sqlite3.connect('stock_data.db')
    cursor = conn.cursor()

    # Create or connect to stock_data table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS stock_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            time TEXT,
            open REAL,
            high REAL,
            low REAL,
            close REAL,
            volume INTEGER
        )
    ''')
    conn.commit()

    # Stock Symbol (e.g., MSFT)
    symbol_to_name = {
        "MSFT": "Microsoft Corporation",
        "AAPL": "Apple Inc.",
        "GOOGL": "Alphabet Inc",
        "AMZN": "Amazon.com Inc.",
        "TSLA": "Tesla, Inc.",
        "FB": "Meta Platforms, Inc.",
        "JPM": "JPMorgan Chase & Co.",
        "V": "Visa Inc.",
        "DIS": "The Walt Disney Company",
        "NFLX": "Netflix, Inc.",
        "PYPL": "PayPal Holdings, Inc.",
        "NVDA": "NVIDIA Corporation",
        "GS": "The Goldman Sachs Group, Inc.",
        "CSCO": "Cisco Systems, Inc.",
        "ADBE": "Adobe Inc.",
        "IBM": "International Business Machines Corporation",
        "T": "AT&T Inc.",
        "PG": "Procter & Gamble Co.",
        "KO": "The Coca-Cola Company",
        "PEP": "PepsiCo, Inc.",
        # Add more symbols and company names as needed
    }

    # Select stock symbol
    selected_symbol = st.selectbox("Select a stock symbol:", list(symbol_to_name.keys()))

    if selected_symbol:
        selected_company_name = symbol_to_name[selected_symbol]
        st.write(f"You selected: {selected_symbol} - {selected_company_name}")

        # User Input
        col1, col2, col3 = st.columns(3)

        with col1:
            stock_date = st.date_input("Time")

        with col2:
            stock_price = st.number_input("Stock Price", step=0.01)

        with col3:
            stock_volume = st.number_input("volume", step=1)

        col4, col5, col6 = st.columns(3)

        # Ensure unique keys for each number_input widget
        with col4:
            stock_open = st.number_input("Open Price", step=0.01, key="open_input")

        with col5:
            stock_high = st.number_input("High Price", step=0.01, key="high_input")

        with col6:
            stock_low = st.number_input("Low Price", step=0.01, key="low_input")


    # "Submit" button to insert data into database
    if st.button("Submit"):
        # Insert the data into the database
        conn = sqlite3.connect('stock_data.db')
        cursor = conn.cursor()

        stock_data = {
            "Symbol": selected_symbol,
            "Time": stock_date,
            "Open": stock_open,
            "High": stock_high,
            "Low": stock_low,
            "Close": stock_price,  # Assuming stock_price corresponds to close price
            "Volume": stock_volume
        }

        cursor.execute('''
            INSERT INTO stock_data (symbol, time, open, high, low, close, volume)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (stock_data["Symbol"], stock_data["Time"], stock_data["Open"],
            stock_data["High"], stock_data["Low"], stock_data["Close"], stock_data["Volume"]))

        conn.commit()
        st.success("Data submitted successfully!")
        # Execute SQL command to select all records from the table
        cursor.execute('SELECT * FROM stock_data')

        # Fetch all rows from the cursor
        rows = cursor.fetchall()

        # Convert the fetched rows into a Pandas DataFrame
        df = pd.DataFrame(rows, columns=["Symbol", "Time", "Open", "High", "Low", "Close", "Volume"])

        # Display the DataFrame using Streamlit
        st.write("Stock Data:")
        st.dataframe(df)



    # "Predict" button to trigger prediction
    if st.button("Predict"):
       

        # Connect to the SQLite database
        conn = sqlite3.connect('stock_data.db')
        cursor = conn.cursor()

        # Fetching all rows from the 'stock_data' table
        cursor.execute('SELECT * FROM stock_data')
        rows = cursor.fetchall()

        # Define column names for the DataFrame
        columns = ["Symbol", "Time", "Open", "High", "Low", "Close", "Volume"]
        df = pd.DataFrame(rows, columns=columns)

        # Ensure the necessary columns exist in the data
        if all(col in df.columns for col in ["Symbol", "Time", "Open", "High", "Low", "Close", "Volume"]):
            # Convert 'Time' column to datetime
            df['Time'] = pd.to_datetime(df['Time'])
            df.set_index('Time', inplace=True)

            # Show a preview of the historical data
            st.subheader("Historical Stock Data")
            st.write("Below are the last 5 records of historical stock data:")
            st.write(df.tail())

            # Handle missing data by resampling and interpolation
            df = df[['Close']].resample('D').mean().interpolate()

            # Prepare the data for Prophet (requires columns: ds, y)
            df_prophet = df.reset_index()
            df_prophet.rename(columns={'Time': 'ds', 'Close': 'y'}, inplace=True)

            # Initialize Prophet and add seasonal components
            model = Prophet()
            model.add_seasonality(name='yearly', period=365.25, fourier_order=10)
            model.add_seasonality(name='weekly', period=7, fourier_order=3)

            # Fit the model
            st.write("Training the prediction model... (this may take a few seconds)")
            model.fit(df_prophet)

            # Create future dates for predictions (5 years ahead)
            future_periods = model.make_future_dataframe(periods=1826)
            forecast = model.predict(future_periods)

            # Display forecasted stock prices with understandable terms
            st.subheader("Forecasted Stock Prices")
    
            forecast_display = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].rename(
                columns={
                    'ds': 'Date',
                    'yhat': 'Predicted Stock Price',
                    'yhat_lower': 'Lower Confidence Bound',
                    'yhat_upper': 'Upper Confidence Bound'
                }
            )
            st.write(forecast_display.tail())

            # Extract key prediction insights
            latest_prediction = forecast_display.iloc[-1]
            

            # Plot the historical data and forecast
            st.subheader("Stock Price Forecast Chart")
            
            # Plotly visualization
            fig = go.Figure()

            # Historical data
            fig.add_trace(
                go.Scatter(
                    x=df_prophet['ds'],
                    y=df_prophet['y'],
                    mode='lines',
                    name='Historical Prices',
                    line=dict(color='blue')
                )
            )

            # Predictions (yhat)
            fig.add_trace(
                go.Scatter(
                    x=forecast['ds'],
                    y=forecast['yhat'],
                    mode='lines',
                    name='Predicted Prices (5 Years)',
                    line=dict(color='red')
                )
            )

            # Annotate future price prediction
            fig.add_annotation(
                x=latest_prediction['Date'],
                y=latest_prediction['Predicted Stock Price'],
                text=f"Predicted: ${latest_prediction['Predicted Stock Price']:.2f}",
                showarrow=True,
                arrowhead=2,
                arrowcolor="green"
            )

            # Chart layout
            fig.update_layout(
                title="Historical and Predicted Stock Prices",
                xaxis_title="Date",
                yaxis_title="Stock Price",
                legend=dict(y=0.5, font=dict(size=12)),
                width=1100,
                height=650
            )

            # Display the chart
            st.plotly_chart(fig)

        else:
            st.error("The required columns are not present in the dataset. Please check the database structure.")

        # Close the database connection
        conn.close()






    if st.button("Clear All Data"):
        # Execute SQL command to delete all records from the table
        cursor.execute('DELETE FROM stock_data')
        conn.commit()
        st.success("All data cleared successfully!")

    # Close the database connection
    conn.close()
