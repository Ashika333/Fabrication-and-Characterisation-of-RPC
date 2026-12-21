import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
x = [8.4,8.6,8.8,9,9.2,9.4,9.6,9.8,10,10.2,10.4,10.6,10.8,11,11.2,11.4,11.6,11.8] 

y = [0,0.49,6.16,16.95,55.01,76.45,86.18,89.41,89.95,91.51,94.37,93.72,92.31,92.01,93.73,94.13,92.45,93.29]
y_errors = [0,0.28,1.04,1.76,3.68,4.73,5.14,5.25,5.31,5.18,5.68,5.48,5.33,5.16,5.20,5.25,5.24,5.30]
plt.xlabel('X Axis (voltage in kV)')
plt.ylabel('Y Axis (% efficiency)')
#plt.plot(x,y,marker = 'o')
plt.errorbar(x, y, yerr=y_errors, fmt='o', ecolor='r', capsize=6, label='Data with errors')
plt.plot(x, y, marker='o', label='Data')
major_ticks = np.arange(8,12.5,0.5)
minor_ticks = MultipleLocator(0.1)
plt.gca().set_xticks(major_ticks)
plt.gca().xaxis.set_minor_locator(minor_ticks)
plt.legend()
plt.show()

