You can use MNE-Python's built-in functions to find and exclude muscle activity bursts from your epochs. Here's a step-by-step guide on how to do it:

### Step 1: Import necessary libraries and load data

First, import the necessary libraries and load your EEG data.

```python
import mne
import numpy as np

# Load data
raw = mne.io.read_raw_fif('your_data_raw.fif', preload=True)
events = mne.read_events('your_data_events.eve')
```

### Step 2: Create an instance of the `BandPass` filter to remove muscle activity

Define a band-pass filter to remove muscle activity. We'll use a 1-40 Hz band-pass filter to remove muscle activity.

```python
# Define the band-pass filter
filter = raw.filter(1, 40)
```

### Step 3: Find bursts of muscle activity

To find bursts of muscle activity, we'll use the `pick_channels` function to pick the channels that are most affected by muscle activity (e.g., `eog` channels).

```python
# Pick eog channels
eog_chans = filter.pick_channels(['eog'])
```

### Step 4: Create a mask for muscle activity bursts

Create a mask for muscle activity bursts by applying the `band-pass filter` to the `eog_chans`.

```python
# Create a mask for muscle activity bursts
mask = eog_chans.apply_filter(None, method='fir', verbose=False)
```

### Step 5: Remove muscle activity bursts from epochs

Now, we can exclude muscle activity bursts from our epochs.

```python
# Create epochs
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=(None, None), 
                    reject=dict(eog=200), load_data=False, verbose=False)

# Exclude muscle activity bursts from epochs
epochs.drop_bad()
```

### Step 6: Save the epochs

Finally, save the epochs to a new file.

```python
# Save the epochs
epochs.save('your_data_epochs-epo.fif')
```

That's it! By following these steps, you should be able to find and exclude muscle activity bursts from your epochs.
