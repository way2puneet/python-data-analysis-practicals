import numpy as np
import pandas as pd

rng = np.random.default_rng(211)
hours = rng.integers(2, 21, size=40)
screen = rng.integers(1, 9, size=40)
marks = 35 + 2.5 * hours - 2 * screen + rng.normal(0, 6, size=40)
df = pd.DataFrame({"gender": rng.choice(["Male", "Female"], size=40),
                   "stream": rng.choice(["BSc", "BCom", "BA"], size=40),
                   "hours": hours, "screen": screen,
                   "marks": marks.round().clip(0, 100).astype(int)})
print(df.head())
print(df.shape)
