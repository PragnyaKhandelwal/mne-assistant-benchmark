You can use the `set_montage` method to add template electrode positions to your `raw` object. Here's how you can modify `raw` in place to include electrode positions:
```python
import mne

# assume 'raw' is your EEG object

# define the desired montage (e.g., 'standard_1020')
montage = 'standard_1020'

# set the montage
raw.set_montage(montage, verbose=False)
```
This will modify `raw` in place by adding the template electrode positions from the specified montage. The `verbose=False` argument is used to suppress any verbose output.

You can then plot topomaps using the `plot_topomap` method:
```python
raw.plot_topomap(ch_type='eeg', show_names=True)
```
This will display a topomap for each channel in your EEG.
