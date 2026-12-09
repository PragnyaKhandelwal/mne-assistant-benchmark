You can use the `mne.filter.resample` function to downsample your data to 250 Hz, and then create epochs around the extracted events. Here's the code:
```python
import mne

# Downsample to 250 Hz
raw_downsampled = raw.filter(resample=250)

# Create epochs around events
events['orig_time'] = events['time'].copy()  # Save original event times
events['time'] -= 0.2  # Shift event times to start of epoch
epochs = mne.Epochs(raw_downsampled, events, tmin=-0.2, tmax=0.5, baseline=(None, 0))
```
Note that we first save the original event times in `events['orig_time']`, since we'll be shifting the event times to start of the epoch. We then create the epochs using `mne.Epochs`, specifying the downsampled raw data, the events with shifted times, and the desired epoch boundaries (`tmin` and `tmax`).

Also, note that we use `baseline=(None, 0)` to exclude baseline correction, since you didn't specify any baseline range.

After running this code, `epochs` will contain the downsampled epochs around the extracted events.
