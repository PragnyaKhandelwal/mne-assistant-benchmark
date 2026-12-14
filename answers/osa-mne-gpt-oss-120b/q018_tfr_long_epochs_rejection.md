## Short answer  
Yes – you can limit artifact rejection to the time window you actually care about by setting `epochs.reject_tmin` and `epochs.reject_tmax` before calling `epochs.drop_bad()` (or `reject_by_annotations`). This tells MNE to compute the peak‑to‑peak thresholds only within that interval, so edge artifacts won’t discard trials you will later analyse.  

## How it works  
* `Epochs.reject_tmin` / `reject_tmax` are attributes that constrain the time period used for the rejection decision. The `drop_bad` method explicitly mentions this behaviour【src:17】.  
* The same mechanism is exercised in the test suite for `reject_by_annotations` with these attributes defined【src:5】.  

## Typical workflow  

```python
import mne

# 1. Create long epochs (e.g. –1 s to 2 s) for TF analysis
epochs = mne.Epochs(raw, events, event_id,
                    tmin=-1.0, tmax=2.0,
                    reject=dict(eeg=150e-6, eog=250e-6),
                    preload=True)

# 2. Restrict rejection to the window of interest
epochs.reject_tmin = -0.2   # start of analysis window
epochs.reject_tmax = 0.8    # end of analysis window
epochs.drop_bad()          # or epochs.reject_by_annotations(...)

# 3. (Optional) Crop to the analysis window before TF computation
epochs.crop(tmin=-0.2, tmax=0.8)
```

*The long epoch length still protects the TF transform from edge effects (e.g., wavelet padding), while the rejection step ignores spurious activity outside the window.*  

## Things to keep in mind  
* Edge artifacts that remain in the data can still leak into the TF estimate if the transform uses long kernels; using multitaper or wavelet methods with adequate padding mitigates this.  
* After rejection you may want to **crop** or **baseline‑correct** the epochs to the exact window you will analyse.  

## Next steps you might try  
1. Compare the number of retained trials with and without `reject_tmin/tmax` to quantify the benefit.  
2. Experiment with different TF methods (Morlet wavelets vs. multitaper) to see how sensitive they are to residual edge activity.  
3. If you have many short‑duration artifacts, consider adding annotations and using `reject_by_annotations` for finer control.
