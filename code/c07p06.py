import numpy as np
import pandas as pd

survey = pd.DataFrame({"members": [4, 5, -999, 3, 0],
                       "income": [25000, -999, 18000, -1, 32000],
                       "gender": ["M", "F", "F", "m", "f"]},
                      index=["H1", "H2", "H3", "H4", "H5"])

print(survey.replace([-999, -1], np.nan))
print()
print(survey.replace({"members": {-999: np.nan, 0: np.nan},
                      "income": {-999: np.nan, -1: np.nan},
                      "gender": {"m": "M", "f": "F"}}))
