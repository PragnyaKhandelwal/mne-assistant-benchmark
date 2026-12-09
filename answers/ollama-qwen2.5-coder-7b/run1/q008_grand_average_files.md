To compute the grand average across participants from individual evoked files (`fnames`), you can use the `mne` library in Python. Below is a step-by-step guide on how to achieve this:

1. Import the necessary modules from `mne`.
2. Load each evoked file.
3. Compute the grand average.

Here's an example code snippet:

```python
import mne

# Assuming 'fnames' is a list of paths to the .ave.fif files
fnames = ['path/to/subject1-ave.fif', 'path/to/subject2-ave.fif', 'path/to/subject3-ave.fif']

# Load the evoked files
evokeds = [mne.read_evokeds(fname, condition='your_condition_name') for fname in fnames]

# Compute the grand average
grand_avg = mne.combine_evoked(evokeds, weights='equal')

# Optionally, save the grand average to a file
grand_avg.save('path/to/grand_average-ave.fif')

# Print the information about the grand average
print(grand_avg)
```

In this example:
- `fnames` is a list of paths to the `.ave.fif` files for each participant.
- `mne.read_evokeds` is used to load each evoked file. Make sure to replace `'your_condition_name'` with the actual condition name used in your evoked files.
- `mne.combine_evoked` is used to compute the grand average. The `weights='equal'` argument specifies that all participants should be given equal weight in the grand average. You can also use other weighting schemes if needed.
- The grand average can be saved to a file using the `save` method.

Make sure you have the `mne` library installed. If not, you can install it using pip:

```sh
pip install mne
```

This will compute the grand average across participants and store it in the `grand_avg` variable.
