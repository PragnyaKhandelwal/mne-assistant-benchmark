## Is something wrong?

Not necessarily. Shorter segments have coarser frequency resolution: a 2-second segment gives bins about 0.5 Hz apart, versus 0.1 Hz for 10 seconds. Low-frequency estimates are especially sensitive because short segments contain few cycles; windowing and DC removal can also change the apparent power there. Zero-padding can add plotted frequency bins, but it cannot restore the resolution of a longer segment.

Also check the method: `Raw.compute_psd()` defaults to Welch, while `Epochs.compute_psd()` defaults to multitaper, so using defaults can mean you’re comparing different estimators.[1][2]

## Make a like-for-like comparison

Use the same method and parameters, and compare the same data samples, channels, and preprocessing. For Welch, setting the same `n_per_seg` across the analyses makes the window length comparable; a 10-second epoch will then contribute more windows than a 2-second epoch, which can reduce estimate variability.

```python
n = round(2 * raw.info["sfreq"])  # 2-second Welch windows
psd_raw = raw.compute_psd(method="welch", n_per_seg=n, n_fft=n, n_overlap=n // 2)
psd_epochs = epochs.compute_psd(method="welch", n_per_seg=n, n_fft=n, n_overlap=n // 2)
```

If you need finer low-frequency resolution, use longer segments/epochs and interpret the 2-second result cautiously. Confirm that the PSD method, window, averaging, frequency limits, and retained data are aligned before concluding there is a problem.

There’s a related discussion on the forum, see: [PSD configuration for EEG frequency bands](https://mne.discourse.group/t/how-to-configure-psd-and-tfr-methods-applied-on-the-delta-and-alpha-band-in-eeg-data/5838).

- Share your `compute_psd()` calls to check whether the settings match.
- Say which low-frequency band you’re focused on, and I can suggest a suitable segment length.
- Ask how to compare Welch and multitaper estimates.
