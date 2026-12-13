To add template electrode positions to your EEG `raw` data for plotting topomaps, you can use the `set_montage` method of the `Raw` object. Specifically, you can use the `make_standard_montage` function to get a montage for the 10-20 system and then apply it to your `raw` data. Here's how you can do it:

```python
import mne

# Assuming 'raw' is your Raw object
raw.set_montage('standard_1020')
```

This code snippet will read the standard 10-20 system montage and apply it to your `raw` data, setting the electrode positions accordingly. Once you have done this, you should be able to plot topomaps using the `plot_topomap` method:

```python
raw.plot_topomap(ch_type='eeg', layout='standard_1020')
```

This will create a topomap for your EEG channels based on the 10-20 system positions.
