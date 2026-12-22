import numpy as np
import pandas as pd

temp = pd.Series([34.5, np.nan, 35.2, np.nan, np.nan, 36.0, np.nan],
                 index=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])

result = pd.DataFrame({"temp": temp,
                       "ffill": temp.ffill(),
                       "bfill": temp.bfill()})
print(result)
