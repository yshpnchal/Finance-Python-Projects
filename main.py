import yfinance as yf
from datetime import date 
import streamlit as st
import plotly.graph_objects as go

# Set page title and layout
st.sidebar.title("Yash's Stock Dashboard")
st.sidebar.write("This dashboard is used to visualize stock data.")

# Add a sidebar for user input and display basic information
ticker = st.sidebar.text_input("Enter a stock ticker symbol", "AAPL")
compare_ticker = None
start_date = st.sidebar.date_input("Start date", date(2020, 1, 1))
end_date = st.sidebar.date_input("End date", date.today())
button = st.sidebar.button("Get Stock Data")

if "show_compare" not in st.session_state:
   st.session_state.show_compare = False

add_button = st.sidebar.button("Add Another Stock to Compare")

if add_button:
   st.session_state.show_compare = True

compare_ticker = None
if st.session_state.show_compare:
   compare_ticker = st.sidebar.text_input("Enter a stock ticker symbol to compare", "MSFT")

normalize = st.sidebar.checkbox("Normalize Data", value=False)

# Download stock data and display basic information
if button:
   try:
      tickers = [ticker.replace(".","-")]
      if compare_ticker:
         tickers.append(compare_ticker.replace(".","-"))

   
      stock_data = yf.download(tickers, start=start_date, end=end_date, auto_adjust=False)['Adj Close']

      if stock_data.empty:
         st.error("No data found for the given ticker symbol and date range.")
      else:
         st.title("Stock Price Comparison Chart")

         if normalize:
            stock_data = stock_data / stock_data.iloc[0]

         fig = go.Figure()
         
         # If single ticker, stock_data is a Series, if multiple tickers, it's a DataFrame
         if len(tickers) == 1:
            fig.add_trace(go.Scatter(x=stock_data.index, y=stock_data, mode='lines', name=tickers[0]))
         else:
            for ticker_name in stock_data.columns:
               fig.add_trace(go.Scatter(x=stock_data.index, y=stock_data[ticker_name], mode='lines', name=ticker_name))
         
         fig.update_layout(title=f"Stock Performance: {', '.join(tickers)}",
                           xaxis_title="Date",
                           yaxis_title="Normalized Price (100 = Start)" if normalize else "Adjusted Close Price (USD)",
                           template="plotly_dark",
                           hovermode="x unified",
                           legend=dict(title="Tickers"))
         st.plotly_chart(fig, use_container_width= True)

         st.subheader("Summary Statistics")
         st.write(stock_data.describe())
   
   except Exception as e:
      st.error(f"An error occurred: {e}")
