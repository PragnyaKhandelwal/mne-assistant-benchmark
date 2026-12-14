### Compute the grand average

```python
import mne

evokeds = [mne.read_evokeds(fname, condition=0) for fname in fnames]
grand_avg = mne.grand_average(evokeds)
```

`condition=0` reads the sole evoked dataset in each file; `mne.grand_average()` then averages the participant-level `Evoked` objects.[1][2]

By default, bad MEG/EEG channels are interpolated in the grand average. If you’d rather exclude channels marked bad in any participant, use `mne.grand_average(evokeds, drop_bads=True)`.[1]

Would you like an example of saving `grand_avg` to a FIF file, or checking that the files have matching channels and time ranges?
