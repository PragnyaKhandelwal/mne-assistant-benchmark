## Short answer

Report the `raw.filter(0.1, 40)` settings. The 16th-order Butterworth isn't what was applied to your data.

## Why the plot shows something different

Per a forum reply, `raw.plot` uses its filter only for visualization and doesn't affect the data in `raw`, so it isn't what you should report.[1] I couldn't find an official doc page stating this. See the related thread: [Reporting filters for publications](https://mne.discourse.group/t/reporting-filters-for-publications/8408).

## What to report

`raw.filter` defaults to a zero-phase FIR filter. These defaults are from my knowledge of the API, and I couldn't retrieve the full `Raw.filter` docstring to check them:

- **Type and band:** band-pass, 0.1–40 Hz
- **Method:** FIR, designed with `firwin`
- **Window:** Hamming
- **Phase:** zero-phase (non-causal)
- **Filter length:** `'auto'`. The length is chosen from the size of the transition regions (6.6 times the reciprocal of the shortest transition band for `fir_window='hamming'` and `fir_design="firwin2"`, and half that for `"firwin"`).[2]
- **Transition bandwidths:** `'auto'` for both. The actual values are in the log.
- **Cutoff definition:** the log reports the -6 dB cutoff frequencies.

## Where to find the exact values

When `verbose` is on (INFO level), `raw.filter` prints the full filter description. It lists the design, window, passband and stopband edges, transition widths, cutoffs and filter length. Re-run with `verbose=True` and copy those numbers. You can also check `raw.info['highpass']` and `raw.info['lowpass']` for the nominal cutoffs.

```python
raw.filter(0.1, 40, verbose=True)
print(raw.info['highpass'], raw.info['lowpass'])
```

To get the filter coefficients themselves, call `mne.filter.create_filter` with the same arguments. It creates a FIR or IIR filter.[2]

## Next steps
- Do you want an example methods-section sentence?
- Do you want to compare your filter's response against a 0.1 Hz high-pass (`mne.viz.plot_filter`)?
- Are you also using notch filtering or resampling? Those should be reported too.
