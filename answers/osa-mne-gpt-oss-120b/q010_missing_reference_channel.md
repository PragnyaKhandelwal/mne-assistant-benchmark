## Re‑referencing to the average

MNE can compute a common‑average reference directly on a `Raw` object, even if the original reference electrode (Cz) is missing – the average will simply be taken over the channels that are present.[1][2]

### 1. Apply the reference in‑place  
```python
# raw is your Raw object
raw.set_eeg_reference(ref_channels='average',
                      projection=False,   # apply directly, not as a proj
                      copy=False)        # modify raw in‑place
```
`ref_channels='average'` tells MNE to use the mean of all EEG channels as the new reference, and `copy=False` keeps the result in the original `raw` variable.[1][2]

### 2. (Optional) Use a projection instead  
If you prefer to keep the original data untouched and add a projection that can be applied later, set `projection=True` (the data will not be altered until you call `raw.apply_proj()`).  

### 3. Verify the change  
```python
print(raw.info['bads'])          # bad channels are excluded automatically
print(raw.info['projs'])         # empty if you applied directly
raw.plot(n_channels=10)          # quick visual check
```

## What to do next?
- Do you need to **save** the re‑referenced file (e.g., `raw.save('avg_ref_raw.fif')`)?  
- Would you like to **inspect** the reference projection before applying it?  
- Are there any **bad channels** you want to mark or exclude from the average?
