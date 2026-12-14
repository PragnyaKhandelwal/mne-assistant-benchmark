**Yes, this is a reasonable approach for amplitude-based rejection, with one caveat for time-frequency work.**

## What the parameters do
Rejection by peak-to-peak amplitude is applied per epoch and channel, and a single channel exceeding the threshold drops the whole trial. The `reject_tmin` and `reject_tmax` attributes limit the span that this check inspects, and the docs say to set them on the epochs object: To constrain the time period used for estimation of signal quality, set ``epochs.reject_tmin`` and ``epochs.reject_tmax``, respectively.[1]

## The caveat: wavelets leak in time
A Morlet wavelet spreads energy over its duration, so an artifact just outside -0.2 to 0.8 s can still affect your window, especially at low frequencies with long wavelets. Rejecting strictly within -0.2 to 0.8 s may keep trials whose edges are contaminated. A reasonable compromise is to pad the rejection window by about half the duration of your longest wavelet. As a rough estimate (my derivation, not from the docs), 4 Hz with 3 cycles gives about 0.4 s on each side.

```python
epochs.reject_tmin = -0.6   # window of interest padded for wavelet spread
epochs.reject_tmax = 1.0
epochs.drop_bad(reject=reject)
```

Compute the TFR on the full -1 to 2 s epochs, then crop to -0.2 to 0.8 s afterward. Keep the padded rejection window in mind when you report results.

## Suggested next steps
- Help me pick the padding from your lowest frequency and `n_cycles`.
- Compare trial counts across rejection windows to see how much the edges actually cost you.
- Consider whether an artifact-specific approach (e.g., `reject_by_annotations`) would be cleaner than amplitude thresholds.
