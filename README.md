# 📈 Atomic Changes

Atomic Changes is a stock market analysis and forecasting web application built using **Python** and **Streamlit**.  
The application allows users to visualize stock data, store historical records, and predict future stock prices using time-series forecasting.

---

## 🚀 Features

- Live stock data using Alpha Vantage API  
- Interactive stock price charts (Plotly)  
- CSV file upload for historical data  
- Manual stock data entry  
- Local data storage using SQLite  
- 5-year stock price forecasting using Prophet  
- Clean multi-page UI with Streamlit Option Menu  

---

## 🧠 Tech Stack

- **Language:** Python  
- **Web Framework:** Streamlit  
- **Data Handling:** Pandas, NumPy  
- **Visualization:** Plotly, Matplotlib  
- **Database:** SQLite (local persistence)  
- **Forecasting Model:** Facebook Prophet  
- **API:** Alpha Vantage (via RapidAPI)  

---

## 📂 Project Structure

Atomic-Changes/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/Atomic-Changes.git
cd Atomic-Changes

2️⃣ Install dependencies
bash
pip install -r requirements.txt
3️⃣ Set API key (Environment Variable)
Windows (PowerShell)

powershell
setx RAPIDAPI_KEY "your_api_key_here"
macOS / Linux

bash
export RAPIDAPI_KEY="your_api_key_here"
Restart the terminal after setting the key.

4️⃣ Run the application
bash

streamlit run app.py

🔐 Environment Variables
Variable	Purpose
RAPIDAPI_KEY	Fetch live stock data

API keys are not stored in the code for security reasons.

⚠️ Important Notes
SQLite is used only for local persistence and is excluded from GitHub.

Prophet forecasting works best with sufficient historical data.

Cloud deployment may require additional system dependencies.

📌 Future Improvements
Add technical indicators (RSI, MACD)

Improve prediction accuracy

User authentication

Cloud database integration

👤 Author
Sarvesh K.V
B.Tech Information Technology
AI & Machine Learning Enthusiast