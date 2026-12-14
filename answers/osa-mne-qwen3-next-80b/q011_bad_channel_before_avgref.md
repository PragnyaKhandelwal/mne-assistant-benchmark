Setting an average reference on noisy EEG data can amplify artifacts because the average reference computes the mean across *all* channels—including bad or noisy ones—then subtracts that mean from each channel. If one or more channels have large artifacts, they dominate the average, causing the noise to appear uniformly across all channels after re-referencing.

### Fix: Pre-process before re-referencing
First, identify and remove bad channels or use a robust reference (e.g., REST or median), or clean the data with ICA before applying average reference.

```python
# Step 1: Mark bad channels (manually or automatically)
raw.info['bads'] = ['EOG', 'ECG', 'Fp1']  # Example: add known bads

# Step 2: Apply ICA to remove artifacts
ica = mne.preprocessing.ICA(n_components=20, random_state=97)
ica.fit(raw)
ica.exclude = [0, 1]  # Example: exclude EOG/heart components
ica.apply(raw)

# Step 3: Set average reference *after* cleaning
raw.set_eeg_reference('average', projection=False)
```

### Why `projection=False`?
Use `projection=False` to directly modify the data. If you use `projection=True`, the reference is stored as a projector and only applied during analysis—this can cause confusion if not handled consistently.

> ⚠️ Always clean your data before re-referencing. The average reference is sensitive to noise and bad channels.

### Follow-up suggestions:
1. How do I automatically detect bad channels in my EEG data?
2. Should I use REST instead of average reference for better accuracy?
3. Can I visualize the effect of re-referencing before and after?
