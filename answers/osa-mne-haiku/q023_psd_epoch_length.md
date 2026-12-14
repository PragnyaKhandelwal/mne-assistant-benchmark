**Probably not a bug.** Low-frequency bins are the most sensitive to segment length, and the three calls may not have used the same settings. Check these before concluding anything is wrong.

## 1. Different default methods
The defaults differ by class. Epochs.[1]compute_psd's method default is 'multitaper', while Raw.compute_psd defaults to Welch's method (the Raw entry lists "welch" as default).[2] If you didn't set `method` explicitly, your three spectra may come from different estimators.

## 2. Welch segment length sets frequency resolution
For Welch, if n_fft is unspecified its default will be the smaller of 2048 or the number of available time samples.[1] So:
- **2 s epochs:** each epoch is a single segment, so resolution is about 0.5 Hz.
- **10 s epochs and continuous data:** segments are capped at 2048 samples. At 500 Hz that is about 4 s, so the 10 s and continuous spectra may use the same segment length and still differ from the 2 s spectrum.

## 3. Fix it by equalizing the settings
To isolate the effect of epoch length, fix the Welch segment length and method for all three. For example, with 2 s segments:

```python
sfreq = raw.info['sfreq']
kw = dict(method='welch', fmin=1, fmax=40,
          n_fft=int(2 * sfreq), n_overlap=int(sfreq))
psd_cont = raw.compute_psd(**kw)
psd_2s = epochs_2s.compute_psd(**kw)
psd_10s = epochs_10s.compute_psd(**kw)
```

If the curves then agree closely, the earlier differences came from settings. Residual differences at low frequencies are expected from spectral leakage and the number of averaged segments. Also check that the same data were kept: rejected epochs or excluded bad-annotation spans change the input to each estimate.

**Follow-up suggestions:**
- Share your sampling rate, `method`, and `n_fft` values, and I can help pin down the cause.
- I can walk through how to choose a segment length for your target band, for example to resolve the alpha peak.
- Would you like the multitaper vs. Welch comparison on the same data?
