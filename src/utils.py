
import pandas as pd
from enum import Enum
import requests

class Tickers:
    """    A class to handle stock tickers from various exchanges.
    It provides methods to retrieve tickers from NYSE, NASDAQ, and AMEX exchanges.
    """ 
    def __init__(self, exchanges=None):
        self._EXCHANGE_LIST = ['nyse', 'nasdaq', 'amex']  
    
    
    # headers and params used to bypass NASDAQ's anti-scraping mechanism in function __exchange2df
        self._HEADERS = {
            'authority': 'api.nasdaq.com',
            'accept': 'application/json, text/plain, */*',
            'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.116 Safari/537.36',
            'origin': 'https://www.nasdaq.com',
            'sec-fetch-site': 'same-site',
            'sec-fetch-mode': 'cors',
            'sec-fetch-dest': 'empty',
            'referer': 'https://www.nasdaq.com/',
            'accept-language': 'en-US,en;q=0.9',
        }

    def _params(self, exchange):
        return (
            ('letter', '0'),
            ('exchange', exchange),
            ('download', 'true'),
        )


    def _exchange2df(self, exchange):
        r = requests.get('https://api.nasdaq.com/api/screener/stocks', headers=self._HEADERS, params=self._params(exchange))
        data = r.json()['data']
        df = pd.DataFrame(data['rows'], columns=data['headers'])
        return df

    def _exchange2list(self, exchange):
        df = self._exchange2df(exchange)
        # removes weird tickers
        df_filtered = df[~df['symbol'].str.contains("\.|\^")]
        return df_filtered['symbol'].tolist()
        print(df_filtered)

    def get_tickers_list(self, NYSE=True, NASDAQ=True, AMEX=True):
        tickers_list = []
        if NYSE:
            tickers_list.extend(self._exchange2list('nyse'))
        if NASDAQ:
            tickers_list.extend(self._exchange2list('nasdaq'))
        if AMEX:
            tickers_list.extend(self._exchange2list('amex'))

        return tickers_list


    
