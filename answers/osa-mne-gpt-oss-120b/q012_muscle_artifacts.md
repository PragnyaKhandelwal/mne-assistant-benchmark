## Why the common fluctuations appear  
`raw.set_eeg_reference('average')` adds an **average‑reference projection** by default rather than changing the data in place. If you later plot the data (which automatically applies projections) or call `apply_proj()` on a dataset that still contains bad or reference channels, the projection can introduce a common‑mode artifact that looks like a large, identical fluctuation on every channel.[1][2]

## Fixing the average reference  
1. **Mark bad/reference channels** so they are excluded from the average.  
2. **Apply the reference directly** (`projection=False`) or, if you prefer a projection, apply it only when needed.  

```python
# 1. Exclude bad channels (including any non‑EEG reference electrode)
raw.info['bads'] = ['EEG 001', 'EEG 002']   # ← adjust to your data

# 2a. Re‑reference the data in place (no projection)
raw.set_eeg_reference('average', projection=False)

# 2b. Or keep a projection and apply it later
# raw.set_eeg_reference('average', projection=True)
# raw.apply_proj()          # apply when you need the re‑referenced data
```

## Detecting and excluding muscle bursts  
MNE provides `annotate_muscle_zscore`, which flags high‑frequency (≈110‑140 Hz) activity typical of muscle artifacts.[3][4] The resulting `BAD_muscle` annotations can be used to drop contaminated epochs automatically.

```python
# 1. Create muscle‑artifact annotations (z‑score > 4 is a common default)
muscle_ann = mne.preprocessing.annotate_muscle_zscore(
    raw, threshold=4.0, ch_type='eeg')   # adjust threshold if needed
raw.set_annotations(muscle_ann)

# 2. Build epochs, rejecting any that overlap a BAD_muscle segment
epochs = mne.Epochs(raw, events,
                    tmin=-0.2, tmax=0.5,
                    reject_by_annotation=True,
                    preload=True)
```

## Next steps you might try  
- **Inspect the annotations** (`raw.annotations`) to verify that muscle bursts are correctly captured.  
- **Adjust the z‑score threshold** if you find too many or too few segments are marked.  
- **Check the final epoch count** (`len(epochs)`) and plot a few epochs to confirm the artifacts are gone.  

Feel free to ask about visualising the annotations, tweaking the reference after bad‑channel updates, or combining muscle detection with other artifact‑rejection methods.
