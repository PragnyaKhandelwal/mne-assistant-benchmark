## Why the “same large noisy fluctuations” appear  

`raw.set_eeg_reference('average')` adds an **average‑reference projector** by default (`projection=True`). The projector is stored but **not applied** to the data, so the original reference (or the common‑mode signal) remains in every channel, showing up as a large, identical fluctuation across all electrodes【src:3】.  

## How to fix it  

1. **Apply the projector** after creating it, **or**  
2. **Create the reference without a projector** (`projection=False`).  

Both approaches give you a correctly average‑referenced `Raw` object.

```python
# Option A – add and then apply the projector
raw.set_eeg_reference('average')      # adds projection (default)
raw.apply_proj()                      # apply it in‑place

# Option B – re‑reference directly (no projector)
raw = raw.set_eeg_reference('average', projection=False)
```

If you have explicit reference channels (e.g., “CMS”, “DRL” in BioSemi), drop them first:

```python
raw.drop_channels(['CMS', 'DRL'])      # remove original reference electrodes
```

You can verify the reference by checking that the mean across EEG channels is near zero:

```python
import numpy as np
eeg_idx = mne.pick_types(raw.info, eeg=True)
np.mean(raw.get_data(picks=eeg_idx), axis=0).std()  # should be ≈0
```

## Quick checklist  

- Exclude bad channels from the reference (they are ignored automatically).  
- Use `projection=False` if you don’t need a projector (simpler for later processing).  
- Call `raw.apply_proj()` if you keep the default projector.

---

**Next steps you might try**  
1. Plot the data before and after re‑referencing to confirm the change.  
2. Run ICA on the average‑referenced data and inspect component topographies.  
3. Save the re‑referenced raw file (`raw.save('sub-avgref_raw.fif')`).
