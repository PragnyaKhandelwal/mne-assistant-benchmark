To compute the grand average across participants using the MNE-Python library, you can follow these steps:

1. Read the evoked files for each participant using `mne.read_evokeds`.
2. Pass the list of evoked objects to `mne.grand_average`.

Here is the complete code to achieve this:

```python
import mne

# List of paths to the evoked files
fnames = ['path_to_participant1-ave.fif', 'path_to_participant2-ave.fif', 'path_to_participant3-ave.fif']

# Read evoked files for each participant
evoked_list = [mne.read_evokeds(f) for f in fnames]

# Compute the grand average
grand_avg = mne.grand_average(evoked_list)

# Optionally, save the grand average to a file
grand_avg.save('grand_average-ave.fif', overwrite=True)
```

### Explanation:
- `fnames` is a list of file paths to the evoked files.
- `mne.read_evokeds(f)` reads each evoked file and returns an `Evoked` object.
- `mne.grand_average(evoked_list)` takes a list of `Evoked` objects and computes the grand average.
- `grand_avg.save('grand_average-ave.fif', overwrite=True)` saves the computed grand average to a file, allowing overwriting if the file already exists.

This code will load the evoked data from each participant, compute the grand average, and store it in the `grand_avg` variable. Optionally, you can save the grand average to a file for later use.
