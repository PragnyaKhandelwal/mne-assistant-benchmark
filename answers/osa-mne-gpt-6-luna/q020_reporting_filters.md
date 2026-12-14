## What to report

The “16th-order Butterworth” shown in `raw.plot()` refers to the browser’s **display filter**, not the filter you applied to the data. The raw browser can apply filtering for visualization; don’t report that setting as your preprocessing filter.[1][2]

With `raw.filter(0.1, 40)` and no other arguments, MNE uses a **band-pass FIR filter** by default—not a Butterworth IIR filter. Report the 0.1–40 Hz passband and, for reproducibility, the filter design details: FIR design (`firwin`), window (Hamming), phase (zero-phase), transition bandwidths, and filter length. MNE chooses the transition bandwidths and length automatically unless you specify them, so use the filtering log to get their actual values for your data.

## Where to find the settings

`raw.info` records the high- and low-pass cutoff metadata, but not the full filter design:

```python
print(raw.info["highpass"], raw.info["lowpass"])
```

For the design details, check the output logged when you called `raw.filter(...)`. If you don’t have it, you can reproduce the call on a copy of the **pre-filtered** data with verbose logging enabled; don’t filter your analysis data a second time. In the paper, describe the settings used for preprocessing, not the browser’s display filter.

There’s a related discussion on the forum, see: [Reporting filters for publications](https://mne.discourse.group/t/reporting-filters-for-publications/8408).

- Share the sampling rate and filtering log to help interpret the exact transition bands and length.
- Ask for a concise methods-section sentence.
- Ask how to report the display filter separately.
