Based on the provided documentation, the difference in power spectra between the 2-second and 10-second epochs is expected. 

The main difference between the two functions `mne.io.Raw.compute_psd` and `mne.Epochs.compute_psd` is that `mne.Epochs.compute_psd` is designed to work with epochs, which are chunks of data of fixed length. When using `mne.Epochs.compute_psd` with epochs of 2 seconds, the PSD is computed for each 2-second segment, whereas when using `mne.io.Raw.compute_psd` with continuous data, the PSD is computed over the entire epoch.

There are several possible reasons why the spectra might differ, especially at low frequencies:

1.  **Windowing effects**: When computing the PSD over a 2-second segment, the windowing effects may be more pronounced, especially at low frequencies. The PSD computed from 10-second epochs or continuous data will have less windowing effects since they are computed over a longer time period.

2.  **Frequency resolution**: The frequency resolution of the PSD is inversely proportional to the time window used. A longer time window (e.g., 10 seconds) will result in a lower frequency resolution, which might explain why the spectra differ at low frequencies.

3.  **Noise and artifacts**: The PSD computed from 2-second segments may be more sensitive to noise and artifacts, especially at low frequencies, since the shorter time window may amplify these effects.

To ensure that the results are consistent, it's recommended to check the following:

*   Verify that the data is correctly preprocessed and that there are no artifacts or noise in the data.
*   Check the parameters used for the PSD computation, such as the time window, frequency resolution, and any additional filtering or processing steps.
*   Consider using a more robust method for PSD computation, such as the multitaper method.

Here's a possible code snippet to compute the PSD using both `mne.io.Raw.compute_psd` and `mne.Epochs.compute_psd`:

```python
# Import necessary libraries
import mne
from mne import read_raw_eeg

# Load data
raw_data = read_raw_eeg('your_file.eeg', preload=True)

# Create epochs
epochs = mne.Epochs(raw_data, raw_data.event_id['rest'], tmin=-1, tmax=1, baseline=None)

# Compute PSD for continuous data
psd_cont = raw_data.compute_psd(fmin=0, fmax=40, method='welch', tmin=-1, tmax=1)

# Compute PSD for epochs
psd_epochs = epochs.compute_psd(fmin=0, fmax=40, method='multitaper', tmin=-1, tmax=1)

# Plot the PSD
import matplotlib.pyplot as plt

plt.plot(psd_cont.f, psd_cont.data.T)
plt.show()

plt.plot(psd_epochs.f, psd_epochs.data.T)
plt.show()
```

By comparing the PSD computed from continuous data and epochs, you can determine whether the difference is due to the windowing effects or other factors.
