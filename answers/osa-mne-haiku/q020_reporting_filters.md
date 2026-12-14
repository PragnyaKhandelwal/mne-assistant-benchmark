## Your filter is probably FIR, not Butterworth

The `raw.filter(0.1, 40)` call most likely used MNE's default FIR method. The docstring says ``'fir'`` will use overlap-add FIR filtering, ``'iir'`` will use IIR forward-backward filtering (via scipy.signal.filtfilt).[1] A Butterworth filter only comes into play for IIR, where if ``iir_params=None`` and ``method="iir"``, 4th order Butterworth will be used.[1] A 16th-order Butterworth therefore doesn't match the default call, so check your script for an IIR call or an earlier filter step.

## What to report

- **Method:** FIR (`method='fir'`), with zero-phase as the default. ``"zero"`` (default) The delay of this filter is compensated for, making it non-causal.[1]
- **Band edges:** 0.1 Hz high-pass and 40 Hz low-pass.
- **Filter length and transition bands:** Both default to `'auto'`. The filter length is chosen based on the size of the transition regions, and the transition bandwidths are computed from the edge frequencies.[1]
- **Window/design:** I didn't confirm the defaults from the docstring. Check the printed log for the exact window and design.

## Where to find the actual values

Run the filter with `verbose=True` so MNE logs the parameters it actually used, then copy them into your methods section. Stating them explicitly also makes the analysis reproducible:

```python
raw.filter(0.1, 40, method='fir', phase='zero', verbose=True)
```

Note that `raw.info['highpass']` and `raw.info['lowpass']` record only the edge frequencies, not the method or order.

I couldn't verify why the browser showed a 16th-order Butterworth. The browser filter is documented as using same defaults as raw.filter(), so the discrepancy is worth investigating before you publish.[2]

Follow-up options:
- Should I look up how to report filter settings for epoched or ICA-based analyses?
- Do you want help tracing where the IIR filter came from in your script?
- Would you like the filtering tutorial's guidance on choosing transition bands?
