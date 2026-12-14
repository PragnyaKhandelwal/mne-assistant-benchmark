## Short answer  
- **Epoch creation** – `mne.Epochs` (and `make_fixed_length_epochs`) drop any segment whose annotation description starts with **“bad”** automatically (`reject_by_annotation=True` by default).[1]  
- **Covariance from epochs** – `mne.compute_covariance` works on the `Epochs` object, so only the retained epochs contribute.[2]  
- **Covariance from raw** – `mne.compute_raw_covariance` **does not** look at annotations; you must either crop the raw data or use `raw.get_data(reject_by_annotation='omit')` before feeding it to the function.[3][4]  
- **Source estimates** – `apply_inverse` uses the evoked data you supply. If that evoked was built from epochs that already excluded bad annotations, the source estimate will be free of those segments. The inverse operator itself does not re‑check annotations.[5]

## How it works under the hood  

| Step | Annotation handling | Key argument |
|------|--------------------|--------------|
| **Raw → Epochs** | Segments overlapping a “bad*” annotation are omitted. | `reject_by_annotation=True` (default) |
| **Raw → Covariance** | No automatic exclusion; you must manually omit bad parts. | No `reject_by_annotation` in `compute_raw_covariance` |
| **Epochs → Covariance** | Only kept epochs are used, so bad annotations are already removed. | – |
| **Raw → ICA / EOG / ECG detection** | Many preprocessing helpers (e.g., `find_eog_events`, `find_ecg_events`, ICA fitting) also respect `reject_by_annotation`.[6][7][8] |
| **Source reconstruction** | Relies on the evoked/epochs you feed it; annotations are not revisited. | – |

## Minimal example  

```python
import mne

raw = mne.io.read_raw_fif('rest_raw.fif', preload=True)

# 1. Mark bad segments (e.g., from visual inspection)
raw.annotations.append(onset=30, duration=5, description='bad segment')

# 2. Create epochs – bad parts are dropped automatically
events = mne.find_events(raw)
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5,
                    reject_by_annotation=True)   # default

# 3. Compute covariance from those epochs
cov = mne.compute_covariance(epochs)

# 4. Build inverse operator and apply it to the evoked average
evoked = epochs.average()
inverse = mne.minimum_norm.make_inverse_operator(raw.info, fwd, cov)
stc = mne.minimum_norm.apply_inverse(evoked, inverse, lambda2=1./9.)
```

If you need a raw‑based covariance that respects annotations, do:

```python
# Exclude bad segments manually
good_raw = raw.copy().crop(tmin=0, tmax=raw.times[-1])  # or use raw.get_data(...)
good_raw = good_raw.load_data()
good_raw.annotations = mne.Annotations([], [], [])   # clear bads
cov = mne.compute_raw_covariance(good_raw)
```

## What to watch out for  

- **`compute_raw_covariance`** never checks annotations; forgetting this can inflate your noise estimate.  
- **`make_fixed_length_epochs`** and most helper functions have a `reject_by_annotation` flag that defaults to `True` (since v0.21).[1]  
- **Channel‑level bads** (`info['bads']`) are always ignored by the inverse operator; they are separate from time‑segment annotations.[5]

## Next steps you might try  

1. **Verify annotation handling** – run `epochs.drop_log` after epoching to see which segments were removed.  
2. **Create a raw‑based covariance that respects annotations** – use `raw.get_data(reject_by_annotation='omit')` and feed the resulting array to `mne.Covariance` manually.  
3. **Automate annotation creation** – use `mne.preprocessing.annotate_amplitude` or `mne.preprocessing.annotate_flat` to generate “bad” annotations before the steps above.
