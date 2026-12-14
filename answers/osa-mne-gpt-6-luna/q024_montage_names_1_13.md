## Add the standard 10–20 montage

```python
raw.set_montage(mne.channels.make_standard_montage("standard_1020"))
```

This assigns MNE’s built-in `standard_1020` template positions to matching channels and modifies `raw` in place. MNE provides built-in standard montages through `make_standard_montage`.[1]

If it raises an error, check that your channel names match the montage’s names (including capitalization) and that the channels are typed as EEG. Then you can plot a topomap, for example with `raw.plot_sensors(show_names=True)`.

Would you like an example for plotting a topomap from an `Evoked` or `Epochs` object?
