import matplotlib.pyplot as plt
from matplotlib import colors
import numpy as np

electrode=input("Enter the name of the electrode type:") # Bakelite or Glass
# Create the data with specific values. Enter the measured surface resistance of the specific elctrode.
data = np.array([[1134.5,1112,1144.5], [1145,906.5,930.5], [1306,1061,1177.5]])
# Create the plot and set dimensions
fig, ax = plt.subplots(figsize=(4,4))  # Adjust figure size as needed

cax=ax.matshow(data,cmap='Oranges_r',extent=[0,18,0,18])#,vmin=800,vmax=1200)


# Draw gridlines (optional, uncomment if needed)
ax.grid(which='major', axis='both', linestyle='-', color='k', linewidth=2)

# Set axis limits for clarity
ax.set_xlim(0, 18)
ax.set_ylim(0, 18)

# Set axis labels
ax.set_xlabel('X Axis(cm)')
ax.set_ylabel('Y Axis(cm)')

# Set tick positions (optional, adjust interval for different square sizes)
ax.set_xticks([0, 6, 12, 18])
ax.set_yticks([0, 6, 12, 18])

cbar=fig.colorbar(cax)
cbar.set_label('Surface Resistance(kΩ/□)')

#for (i,j),val in np.ndenumerate(data):
    #ax.text(j*6+3,i*6+3,f'{val}',ha='center',va='center',color='white')

plt.title(f'Surface Resistance of\n{electrode} Electrode 2')   
# Adjust layout to prevent overlapping elements
plt.tight_layout()

plt.show()
