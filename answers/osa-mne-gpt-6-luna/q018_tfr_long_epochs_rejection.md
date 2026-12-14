## Yes—with a buffer around the analysis window

Keeping the longer epochs for the time-frequency transform while restricting epoch rejection to a shorter interval is reasonable. `reject_tmin` and `reject_tmax` limit the time span considered for rejection; they do not crop the epoch itself. MNE’s tests include rejection with these bounds, including annotation-based rejection.[1]

Avoid setting the rejection interval *exactly* to −0.2–0.8 s without considering temporal smearing: wavelets or windowed estimates can let artifacts just outside the ROI affect values inside it. Include a margin based on the temporal support of your longest time-frequency window (usually at the lowest frequency), then crop the resulting TFR to your ROI.

```python
epochs = mne.Epochs(
    raw, events, tmin=-1.0, tmax=2.0,
    reject=reject,
    reject_tmin=-0.3, reject_tmax=0.9,  # example buffer around the ROI
)
```

Choose the buffer based on your TFR settings rather than treating 0.1 s as a default. Also check what is causing the edge-related drops: peak-to-peak rejection and annotation-based rejection may need different handling.

To tailor the bounds, share your lowest frequency and wavelet/window settings; I can help estimate a suitable buffer. I can also show how to crop the TFR to −0.2–0.8 s or inspect which rejection criteria are dropping trials.
