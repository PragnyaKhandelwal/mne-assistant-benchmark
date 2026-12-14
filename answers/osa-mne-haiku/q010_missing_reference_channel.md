Adding Cz back as an all-zero channel, placing it with a montage, and then applying the average reference is the standard approach. Because `raw` is modified in place, the result stays in `raw`.

```python
import mne

raw.load_data()  # needed if raw was not loaded into memory
mne.add_reference_channels(raw, ref_channels='Cz', copy=False)  # adds a zero-valued Cz
raw.set_montage('standard_1020')  # assumes standard 10-20 names; use your own montage if needed
raw.set_eeg_reference('average', projection=False)
```

**Why this order matters**

- **Add the channel first:** Reference channels are added to data that were not included during recording, and these added channels consist of all zeros.[1] Once Cz exists in the data, the average reference includes it, which is what you want.
- **Set the montage after adding Cz:** The montage has to be applied after the reference channel is added. Applying a montage will only set locations of channels that exist at the time it is applied.[1] If Cz has no position, the average reference will still run, but Cz will not be placed correctly for plots and interpolation.
- **Keep `projection=False`:** This applies the average reference to the data directly. With `projection=True`, the average reference is added as a projection and is not applied to the data, so you would need `raw.apply_proj()` afterwards.[2]

Check `raw.info['bads']` before re-referencing, since bad channels affect the average. You can confirm the result with `raw.get_data(picks='Cz')`, which should now be nonzero.

Follow-up options:
- Do you want help choosing or setting a montage that matches your electrode names?
- Would you like to see how to handle bad channels before the average reference?
- Do you need the reference applied to epochs instead of raw?
