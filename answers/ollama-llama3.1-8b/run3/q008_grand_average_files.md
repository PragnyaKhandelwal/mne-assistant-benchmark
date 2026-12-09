You can use the `MNE-Python` library to compute the grand average across participants. Here's a step-by-step guide:

1. Load the evoked files:
```python
import mne

grand_avg = []
for fname in fnames:
    evoked = mne.read_evoked(fname)
    grand_avg.append(evoked)
```
This will load each evoked file and append it to the `grand_avg` list.

2. Compute the grand average:
```python
grand_avg = mne.combine_evoked(grand_avg, weights='nave')
```
Here, `nave` stands for "number of average" and it's a built-in weights option in `MNE-Python` that computes the average of the evoked responses. You can also use other weights options, such as `equal` or `length`, depending on your needs.

3. Save the grand average:
```python
mne.write_evoked(fname, grand_avg, overwrite=True)
```
Replace `fname` with a desired output file path and name.

Note that this will overwrite any existing file at the specified path. If you want to avoid overwriting, you can change the `overwrite` parameter to `False`.

This will give you the grand average across participants, stored in the `grand_avg` variable. You can further analyze or visualize this data as needed.

Also, make sure that you have the correct file paths and that the evoked files are in the correct format. If you have any issues or questions, feel free to ask! 

Here's a complete code snippet:
```python
import mne

fnames = [...]  # your list of evoked file paths

grand_avg = []
for fname in fnames:
    evoked = mne.read_evoked(fname)
    grand_avg.append(evoked)

grand_avg = mne.combine_evoked(grand_avg, weights='nave')

mne.write_evoked('grand_avg-ave.fif', grand_avg, overwrite=True)
```
