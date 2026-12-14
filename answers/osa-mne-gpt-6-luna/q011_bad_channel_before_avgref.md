## What’s happening

Average reference subtracts the mean of the included EEG channels from every EEG channel. If one channel is very noisy and hasn’t been marked bad, some of its noise gets copied into every channel as a common fluctuation. Mark bad channels before computing the reference; MNE’s API supports applying the average reference directly to the data with `projection=False`.[1]

## Fix `raw` in place

Replace the example name with the channel(s) you’ve identified as bad. This also recomputes the reference if you already applied an average reference directly:

```python
raw.info["bads"] = list(set(raw.info["bads"]) | {"EEG 023"})  # replace with your bad channel(s)
raw.set_eeg_reference(
    ref_channels="average",
    projection=False,
    ch_type="eeg",
)
```

The bad channel remains in `raw` but is excluded from the reference average; the other EEG channels are then referenced to the average of the remaining good EEG channels. If you used `projection=True` earlier, instead rebuild the reference from the original, unreferenced data after marking bad channels.

There’s a related discussion on the forum, see: [Average referencing EEG data](https://mne.discourse.group/t/average-referencing-eeg-data/3136).

If no single bad channel explains the fluctuation, inspect the original reference electrode and the recording before re-referencing—this common-mode noise may have another source.

Would you like help identifying candidate noisy channels from a plot? I can also show how to check the referenced data or handle a previously added average-reference projector.
