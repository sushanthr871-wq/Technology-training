import numpy as np
help(np)
a=np.array([1,2,3,4,5])
#chart 1
import pandas as pd
import matplotlib.pyplot as plt

days=["MON","TUE","WED","THR","FRI","SAT","SUN"]

screen_time=[95,120,80,140,60,170,110]
plt.bar(days, screen_time)
plt.title('My Screen Time by Day')
plt.xlabel("Day")
plt.ylabel("Minutes")
plt.show()