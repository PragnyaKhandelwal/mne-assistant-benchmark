In MNE-Python, during the process of computing covariance, epochs, or source estimates, the data from manually annotated bad segments is automatically excluded. This is because MNE-Python uses the `bads` attribute of the `Raw` object to identify and exclude these segments from further analysis.

Here's a brief overview of how this works:

1. **Manual Annotation**: You manually annotate bad segments in your resting-state data. These annotations are stored in the `bads` attribute of the `Raw` object.

2. **Exclusion During Analysis**: When you compute covariance, epochs, or source estimates, MNE-Python checks the `bads` attribute and excludes any data segments that are marked as bad. This ensures that only good data is used for these computations.

Here is a simple example to illustrate this:

```python
import mne

# Load your raw data
raw = mne.io.read_raw_fif('your_data.fif')

# Manually annotate bad segments
raw.info['bads'] = ['MEG0113', 'EEG051', 'EEG052']  # Example bad channels

# Compute covariance
cov = mne.compute_covariance(raw, tmax=20, method='shrunk')

# Compute epochs
events = mne.find_events(raw)
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, baseline=None)

# Compute source estimates
src = mne.setup_source_space(subject='your_subject', spacing='oct6', surface='white', n_jobs=2)
inverse_operator = mne.minimum_norm.make_inverse_operator(raw.info, src, cov, reg=0.05)
stc = mne.minimum_norm.apply_inverse(epochs, inverse_operator, lambda2=1.0 / 9.0, method='MNE')
```

In each of these steps, MNE-Python automatically excludes the data from the segments that are marked as bad in the `bads` attribute of the `Raw` object. This ensures that the analysis is performed on clean and reliable data.
