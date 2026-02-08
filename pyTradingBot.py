import numpy as np
import pandas as pd
from datetime import date, timedelta

import vectorbt as vbt

tickers = ['nvda', ]
end = date.today()
start = end - timedelta(days=365)

price_hist = vbt.YFData.download(tickers, start=start.isoformat(), end=end.isoformat()).get('Close')
price_hist

fast_ma = vbt.MA.run(price_hist, [5, 10, 15, 20], short_name='fast')
slow_ma = vbt.MA.run(price_hist, [50, 50, 50, 50], short_name='slow')

entries = fast_ma.ma_crossed_above(slow_ma)
exits = fast_ma.ma_crossed_below(slow_ma)

pf = vbt.Portfolio.from_signals(price_hist, entries, exits)
pf.total_return()
