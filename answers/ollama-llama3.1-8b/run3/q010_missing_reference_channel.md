You can use the `re-reference` function in MNE-Python to re-reference your EEG data to the average of all electrodes. Here is a simple example:
```python
import mne

raw = mne.io.read_raw_fif('your_file.fif')  # assuming this is where your raw data is

# set the reference electrode (in this case, Cz)
raw.set_eeg_reference(ref_channels=['Cz'])  # note that Cz is not in the file, but it's used as reference

# re-reference to the average of all electrodes
raw.set_eeg_reference(ref_channels=raw.info['ch_names'])  # this will average all electrodes

raw.save('your_file_ref.fif')  # save the re-referenced file
```
However, this will re-reference the data to the Cz channel, which is not present in the file. To re-reference to the average of all electrodes, you can use:
```python
raw.set_eeg_reference(projection=True)
```
This will re-reference the data to the average of all electrodes and store it in the `raw` object.

Note that `raw` is an MNE-Python object, not a file. If you want to save the re-referenced data to a file, you can use the `save` method, as shown above.

Alternatively, you can use the `re-reference` function with the `set_eeg_reference` method, but in this case, you need to specify `projection=True`:
```python
raw.set_eeg_reference(ref_channels=raw.info['ch_names'], projection=True)
```
