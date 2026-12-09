You can use the `set_montage` function from MNE-Python to add electrode positions to your `raw` object. Here's how you can do it:

```python
from mne import read_montage
from mne.channels import read_montage as read_montage_channels

# Assuming you're using the 'standard_1020' montage
montage = read_montage('standard_1020')
raw.set_montage(montage)
```

However, in your case, since you have channels named with the standard 10-20 system but no electrode positions, you would need to specify a custom montage. You can create a custom montage with the `read_montage_channels` function:

```python
from mne.channels import read_montage as read_montage_channels

# Define your channel names (standard 10-20 system)
ch_names = ['Fp1', 'Fp2', 'F7', 'F3', 'Fz', 'F4', 'F8', 'C3', 'Cz', 'C4', 'T3', 'T5', 'T4', 'T6', 'P3', 'Pz', 'P4', 'O1', 'O2']

# Specify the montage positions (in meters)
ch_pos = np.array([
    [-0.105, -0.035, 0.075],  # Fp1
    [0.105, -0.035, 0.075],   # Fp2
    [-0.11, -0.025, 0.075],   # F7
    [-0.065, 0.025, 0.075],   # F3
    [0, 0.075, 0.075],        # Fz
    [0.065, 0.025, 0.075],    # F4
    [0.11, -0.025, 0.075],    # F8
    [-0.095, 0.045, 0.075],   # C3
    [0, 0.075, 0.075],        # Cz
    [0.095, 0.045, 0.075],    # C4
    [-0.135, 0.005, 0.075],   # T3
    [-0.095, -0.045, 0.075],  # T5
    [0.095, -0.045, 0.075],   # T4
    [0.135, 0.005, 0.075],    # T6
    [-0.105, 0.035, 0.075],   # P3
    [0, 0.075, 0.075],        # Pz
    [0.105, 0.035, 0.075],    # P4
    [-0.135, -0.02, 0.075],   # O1
    [0.135, -0.02, 0.075],    # O2
])

# Create a custom montage
custom_montage = read_montage_channels(ch_names, pos=ch_pos)

# Apply the custom montage to your raw object
raw.set_montage(custom_montage)
```

This will modify your `raw` object in place and add the electrode positions. You can now plot topomaps using the `plot_topomap` function from MNE-Python.

```python
import matplotlib.pyplot as plt

# Plot the topomap for one of the channels
raw.plot_topomap(ch_names[0])
plt.show()
```
