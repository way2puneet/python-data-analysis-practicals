import numpy as np

marks = np.array([78, 35, 62, 90])
print("After grace marks:", marks + 5)
print("Short of 100     :", 100 - marks)

prices = np.array([250, 1200, 499, 75])
gst = prices * 0.18
print("GST at 18%       :", gst)
print("Price with GST   :", prices + gst)
