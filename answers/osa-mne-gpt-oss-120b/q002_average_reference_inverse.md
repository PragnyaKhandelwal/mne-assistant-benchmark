## Re‑referencing to the common average

MNE‑Python provides a dedicated helper that can either **apply** the average reference in‑place or add it as a **projection** (so you can apply it later with `raw.apply_proj()`). For source‑localisation pipelines it is common to apply the reference directly, but you can keep it as a projection if you prefer to keep the original data untouched.

### Code (in‑place average reference)

```python
import mne

# `raw` is your existing Raw object containing EEG channels
# Apply average reference directly (no projection)
raw.set_eeg_reference(ref_channels='average', projection=False)
# or equivalently:
# mne.set_eeg_reference(raw, ref_channels='average', projection=False)
```

* `ref_channels='average'` tells MNE to use the common average reference.[1][2]
* `projection=False` applies the reference to the data immediately; set it to `True` if you want a lazy projection instead.[1][2]

After this step the EEG channels are re‑referenced and you can proceed with forward modelling, noise‑covariance estimation, and dSPM source localisation.

## Quick checks

```python
print(raw.info['bads'])          # ensure no reference channel is marked bad
print(raw.get_data().mean(axis=0).std())  # should be close to zero after average reference
```

## Next steps you might explore

1. **Create the forward model** (`mne.make_forward_solution`) now that the EEG reference is set.  
2. **Compute the noise covariance** (`mne.compute_covariance` or `mne.compute_raw_covariance`).  
3. **Apply the inverse operator** (`mne.minimum_norm.apply_inverse`) to obtain dSPM source estimates.
