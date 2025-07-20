import streamlit as st
from navigation import main as navigation_main
import yfinance as yf
from src.utils import Tickers
import pandas as pd

tickers = Tickers()
tk = tickers.get_tickers_list()





 
if __name__ == "__main__":
    navigation_main() 
    selected_ticker = st.selectbox(label="tickers",options=tk)
    
    st.text(selected_ticker)

    if len(selected_ticker) > 0:
        ticker= yf.Ticker(selected_ticker)

        st.text('Name: ' +  ticker.info['displayName'])
        st.text('Industry: ' +  ticker.info['industry'])
        st.text('Country: ' +  ticker.info['country'])
        st.text('Exchange: ' +  ticker.info['exchange'])

        st.dataframe(ticker.history(period='1y').tail(10))


        options = ticker.options
        expiries = list(options)

        expiries_chosen = st.multiselect(label='Expiry Dates: ', options=list(options))
        

        overall_df = pd.DataFrame()
        if len(expiries_chosen) == 0:

        
            for expiry in expiries:
                calls = pd.DataFrame(ticker.option_chain(expiry).calls)
                calls.columns=[col.capitalize() for col in calls.columns]
                calls["Type"] = "Call"
                calls["Expiry"] = expiry
                overall_df = pd.concat([overall_df, calls], ignore_index=True)

                puts = pd.DataFrame(ticker.option_chain(expiry).puts)
                puts.columns=[col.capitalize() for col in puts.columns]
                puts["Type"] = "Put"
                calls["Expiry"] = expiry

                overall_df = pd.concat([overall_df, puts], ignore_index=True)


            avg_strike = overall_df['Strike'].mean()
            sum_volume = overall_df['Volume'].sum()
            st.text('Average Strike Price: ' + str(avg_strike))
            st.text('Total Volume: ' + str(sum_volume))
            st.dataframe(overall_df)

        else:
            for expiry in expiries_chosen:
                calls = pd.DataFrame(ticker.option_chain(expiry).calls)
                calls.columns=[col.capitalize() for col in calls.columns]
                calls["Type"] = "Call"
                calls["Expiry"] = expiry
                overall_df = pd.concat([overall_df, calls], ignore_index=True)
               

                puts = pd.DataFrame(ticker.option_chain(expiry).puts)
                puts.columns=[col.capitalize() for col in puts.columns]
                puts["Type"] = "Put"
                puts["Expiry"] = expiry
                overall_df = pd.concat([overall_df, puts], ignore_index=True)

            avg_strike = overall_df['Strike'].mean()
            sum_volume = overall_df['Volume'].sum()
            st.text('Average Strike Price: ' + str(avg_strike))
            st.text('Total Volume: ' + str(sum_volume))
            st.dataframe(overall_df)
