Probably nothing is wrong. Several things can legitimately change the spectrum, and low frequencies are where they matter most.

## Likely causes

- **Different default methods.** `Raw.compute_psd` defaults to `'welch'`, but `Epochs.compute_psd` defaults to `'multitaper'`.[1][2] If you used the defaults, you compared two different estimators. Set `method=` explicitly in both.
- **Frequency resolution.** Resolution is roughly 1/segment length. 2-s epochs give about 0.5 Hz bins and 10-s epochs about 0.1 Hz bins. The delta band is poorly resolved in 2-s epochs, and the 1/f slope is steep there, so leakage and bin width change the estimate a lot.
- **Welch segment length.** In `psd_array_welch`, `n_fft` defaults to 256 samples, and `n_per_seg` defaults to `n_fft`.[3] On continuous data, the segment length is therefore set by `n_fft`, not by your epoch length. Your three analyses may be using different effective windows, so set `n_fft`, `n_per_seg` and `n_overlap` explicitly.
- **Detrending and DC.** `compute_psd` has a `remove_dc` option. Short epochs with slow drifts leak power into the lowest bins.
- **Filtering and edge effects.** A high-pass filter or baseline correction applied to the data affects short epochs more than long ones. Rejection thresholds can also drop different data in each case.

## Making them comparable

```python
kw = dict(method='welch', fmin=0.5, fmax=40,
          n_fft=int(10*sfreq), n_per_seg=int(10*sfreq))  # same window
psd_raw = raw.compute_psd(**kw)
psd_ep  = epochs.compute_psd(**kw)  # epochs must be >= n_per_seg
```

Epochs shorter than `n_per_seg` get zero-padded, so use the same segment length everywhere, or build 2-s segments from the continuous data with Welch `n_per_seg=2*sfreq`. Compare in dB or on a log axis.

There's also a related forum discussion about epoch length and PSD settings: [How to configure PSD and TFR methods applied on the delta and alpha band](https://mne.discourse.group/t/how-to-configure-psd-and-tfr-methods-applied-on-the-delta-and-alpha-band-in-eeg-data/5838).

## Next steps

1. Share your `compute_psd` calls and filter settings, and I can pinpoint the cause.
2. I can show how to plot the three spectra together on a log-log axis.
3. We can discuss which window length suits your delta/theta questions.
