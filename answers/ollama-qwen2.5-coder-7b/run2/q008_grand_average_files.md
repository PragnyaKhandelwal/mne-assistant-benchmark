To compute the grand average across participants using MNE-Python, you can follow these steps:

1. Load each evoked file.
2. Concatenate them into a single evoked object.
3. Compute the grand average.

Here's a step-by-step guide:

1. **Import the necessary library:**

```python
import mne
```

2. **Define the list of file paths:**

```python
fnames = ['path/to/participant1-ave.fif', 'path/to/participant2-ave.fif', 'path/to/participant3-ave.fif', ...]
```

3. **Load the evoked files and concatenate them:**

```python
# Load the first evoked file
evoked_list = [mne.read_evokeds(f, verbose='error')[0] for f in fnames]

# Concatenate the evoked files
grand_avg = mne.grand_average(evoked_list, verbose='error')
```

4. **Store the grand average evoked object:**

```python
# Now grand_avg is your grand average evoked object
```

### Explanation:

- `mne.read_evokeds(f, verbose='error')`: This function reads the evoked file specified by the path `f`. The `[0]` at the end extracts the first (and only) evoked object from the list returned by `read_evokeds`.
- `mne.grand_average(evoked_list, verbose='error')`: This function takes a list of evoked objects and computes their grand average. The `verbose='error'` argument suppresses non-error messages, which can be useful for cleaner output.

### Additional Notes:

- Ensure that all the evoked files have the same condition (i.e., they are all for the same event or condition).
- If the evoked files are for different conditions, you would need to load and average them separately for each condition and then combine them if necessary.

This approach will give you a grand average evoked object that you can use for further analysis or visualization.
