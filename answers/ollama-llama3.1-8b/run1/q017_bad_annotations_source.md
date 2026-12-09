In MNE-Python, you can exclude annotated segments from analysis by specifying the `tmin` and `tmax` parameters when creating a `Raw` object or using the `crop` method on an existing `Raw` object. This is also known as "epoching".

Here's what happens when you use MNE-Python's functions for covariance, epochs, and source estimates:

1. **Covariance**: When you call `cov` on an MNE-Python `Raw` object, it will use the entire data, including annotated segments, to compute the covariance matrix. However, if you specify a `tmin` and `tmax` range that excludes the annotated segments, only the good data will be used.
2. **Epochs**: When creating epochs using `Epochs.from_raw`, you can specify a `tmin` and `tmax` range that excludes the annotated segments. MNE-Python will automatically exclude the bad data from the epochs. You can also use the `event_id` to specify which events to include in the epochs, and MNE-Python will automatically exclude the bad data associated with those events.
3. **Source estimates**: When computing source estimates using `sLORETA` or `dSPM`, MNE-Python will use the entire data, including annotated segments, by default. However, if you specify a `tmin` and `tmax` range that excludes the annotated segments, only the good data will be used.

To exclude annotated segments, you need to ensure that the `tmin` and `tmax` parameters are set to exclude the bad data. You can do this by specifying the start and end times of the good data, or by using the `drop_bad` parameter when creating epochs.

Here's some example code to illustrate this:
```python
import mne

# Assume you have a Raw object called 'raw'
raw = mne.io.read_raw_fif('your_raw_file.fif')

# Annotate some bad segments
raw.annotations.append('bad_segment', 100, 200)

# Compute covariance, excluding bad segments
cov = mne.cov.cov(raw.copy().crop(0, 100))  # exclude bad segment

# Create epochs, excluding bad segments
events = mne.find_events(raw)
epochs = mne.Epochs.from_raw(raw, events, tmin=0, tmax=100)  # exclude bad segment

# Compute source estimates, excluding bad segments
source_estimates = mne.solutions.sLORETA(raw.copy().crop(0, 100))  # exclude bad segment
```
In summary, MNE-Python will automatically exclude annotated segments from analysis if you specify the correct `tmin` and `tmax` parameters or use the `drop_bad` parameter when creating epochs.
