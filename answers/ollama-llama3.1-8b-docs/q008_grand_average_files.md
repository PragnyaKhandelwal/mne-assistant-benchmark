To compute the grand average across participants, you can use the `mne.grand_average` function. Here's how you can do it:

```python
grand_avg = mne.grand_average(all_inst=fnames)
```

In this code, `fnames` is a list of paths to the evoked files (each containing a single condition) for each participant. The `grand_average` function will compute the grand average of these files and store it in the `grand_avg` variable.

Note that this function will also interpolate bad channels based on the `interpolate_bads` parameter, which is set to `True` by default. If you want to drop bad channels instead, you can set `interpolate_bads` to `False` and set `drop_bads` to `True`. 

Example:
```python
import mne
fnames = [path1, path2, path3]  # list of paths to evoked files
grand_avg = mne.grand_average(all_inst=fnames)
```

This will compute the grand average of the evoked files at `path1`, `path2`, and `path3`, and store it in the `grand_avg` variable.
