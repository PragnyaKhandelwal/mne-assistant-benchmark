To find and remove short bursts of muscle activity from your EEG recordings, you can use a combination of methods, including visual inspection, threshold-based filtering, and machine learning techniques. Here's a step-by-step guide on how to achieve this:

### 1. Load Your Data
First, load your raw EEG data and event annotations.

```python
import mne

# Load the raw EEG data
raw = mne.io.read_raw_fif('your_eeg_file.fif', preload=True)

# Load the events
events = mne.find_events(raw)
```

### 2. Visual Inspection
Visual inspection is a crucial first step. Plot the EEG data and events to identify bursts of muscle activity.

```python
# Plot raw data with event markers
raw.plot(events=events)
```

### 3. Define a Threshold for Muscle Activity
Muscle activity in EEG is often characterized by high-amplitude artifacts. Define a threshold based on visual inspection to identify these bursts.

```python
# Set a threshold for muscle activity
threshold = 200  # This value should be adjusted based on your data
```

### 4. Identify Muscle Activity Bursts
Use the threshold to identify bursts of muscle activity in the EEG data.

```python
# Create a function to detect muscle activity bursts
def detect_muscle_bursts(raw, threshold):
    epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, preload=True)
    muscle_bursts = []
    for epoch in epochs:
        if abs(epoch.get_data()).max() > threshold:
            muscle_bursts.append(epoch.events[0][0])
    return muscle_bursts

# Detect muscle activity bursts
muscle_bursts = detect_muscle_bursts(raw, threshold)
```

### 5. Remove Muscle Activity Bursts from Epochs
Create epochs without the muscle activity bursts.

```python
# Exclude detected muscle bursts from the events
events_filtered = mne.event.find_events(raw, stim_channel='STI 014', min_duration=0.001)
events_filtered = [event for event in events_filtered if event[0] not in muscle_bursts]

# Create epochs without muscle activity bursts
epochs = mne.Epochs(raw, events_filtered, tmin=-0.2, tmax=0.5, preload=True)
```

### 6. Save or Use the Epochs
Now, `epochs` contains epochs without the detected muscle activity bursts.

```python
# Save the epochs
epochs.save('epochs_without_muscle_activity.fif', overwrite=True)

# Alternatively, use the epochs for further analysis
```

### 7. Validate the Epochs
It's always a good idea to validate the epochs to ensure they meet your analysis criteria.

```python
# Plot the epochs
epochs.plot()
```

### Summary
By following these steps, you can identify and remove short bursts of muscle activity from your EEG recordings. This process involves visual inspection, threshold-based filtering, and creating epochs without the detected bursts. Adjust the threshold and other parameters as needed based on your specific data characteristics.
