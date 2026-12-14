## Create `epochs`

MNE expects EEG data in **volts**, so convert your microvolt values by multiplying by `1e-6`. `EpochsArray` accepts data shaped `(n_epochs, n_channels, n_times)` and an `Info` object.[1]

```python
import mne

info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types="eeg")
epochs = mne.EpochsArray(data * 1e-6, info, tmin=0.0)
```

Set `tmin` to the actual start time of each epoch (for example, `-0.2` if epochs begin 200 ms before the event). MNE’s EEG amplitude conventions are in volts, while its plots typically display EEG amplitudes in microvolts.[1]

I can also show how to add event labels, attach an electrode montage, or apply baseline correction.
