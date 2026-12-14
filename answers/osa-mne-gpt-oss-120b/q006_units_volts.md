**Parsing the BDF status channel**

`mne.io.read_raw_bdf` automatically treats any channel named *status* or *trigger* as a stimulus channel when `stim_channel='auto'` (the default). Specify it explicitly if the name differs, e.g.:

```python
raw = mne.io.read_raw_bdf('myfile.bdf', preload=True,
                         stim_channel='status')   # ← status → STIM channel
```

The integer codes in that channel can then be turned into events with `mne.find_events` (or `mne.events_from_annotations`).[1]  

**Creating an Epochs object from a NumPy array**

MNE expects data in **volts**, so convert the micro‑volt values first. Then build an `Info` object (all channels are EEG unless you have a separate status channel) and feed the array to `EpochsArray`.[2][3]

```python
import numpy as np, mne

# 1️⃣ Convert µV → V
data_volts = data * 1e-6

# 2️⃣ Info structure (all EEG; add a 'stim' type if you keep the status channel)
info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types='eeg')

# 3️⃣ Dummy events – each epoch starts at time 0 (replace with real events if you have them)
n_epochs = data_volts.shape[0]
events = np.column_stack([np.arange(n_epochs), np.zeros(n_epochs, int), np.ones(n_epochs, int)])

# 4️⃣ Build the EpochsArray
epochs = mne.EpochsArray(data_volts, info, events=events, tmin=0.0)
```

If the last column of `data` is the status channel, drop it from the EEG data before step 2 and use its values to construct `events` instead of the dummy ones.

**Why amplitudes look correct**

`EpochsArray` stores the data in volts, and all downstream plotting functions (e.g., `epochs.plot_average()`) use the same scaling, so the ERP amplitudes will be displayed in µV after the automatic `1e6` factor applied by the plot routine.

---

**Next steps you might try**

1. Replace the dummy `events` with real triggers extracted from the status channel (`mne.find_events` on a `Raw` object or manual parsing).  
2. Add a baseline correction (`epochs.apply_baseline((-0.2, 0))`) before averaging.  
3. Save the epochs to a FIF file (`epochs.save('my-epochs-raw.fif')`) for later reuse.
