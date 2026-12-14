## Down‑sample the continuous data  

`raw.resample()` automatically applies an anti‑aliasing low‑pass filter, so you don’t need a separate filter step.[1]  

```python
# make a copy to keep the original raw intact
raw_ds = raw.copy().resample(sfreq=250)   # 1000 → 250 Hz
```

## Create epochs around every event  

`mne.Epochs` builds epoched data from a `Raw` object and an events array; you can specify the time window with `tmin`/`tmax`.[2]  

```python
epochs = mne.Epochs(
    raw_ds,               # the down‑sampled Raw
    events,               # output of mne.find_events()
    event_id=None,        # keep all event types
    tmin=-0.2,            # start 200 ms before each event
    tmax=0.5,             # end 500 ms after each event
    preload=True,         # load data into memory for fast access
)
```

`epochs` now holds the epoched data at 250 Hz, reducing memory usage while preserving the required temporal range.

## Quick sanity check  

```python
print(epochs.info["sfreq"])   # should be 250.0
print(epochs.times[:5])       # first few time points (in seconds)
```

---

**Next steps you might try**

1. **Baseline‑correct** the epochs (e.g., `epochs.apply_baseline((-0.2, 0))`).  
2. **Reject noisy epochs** by setting a `reject` dictionary in the `Epochs` call.  
3. **Save to disk** with `epochs.save('my_epochs-epo.fif', overwrite=True)`.
