Yes, `mne.Epochs` has `reject_tmin` and `reject_tmax` for this. I couldn't pull their full docstring entry, so check the parameter description in the [Epochs API docs](https://mne.tools/stable/generated/mne.Epochs.html). From memory, they restrict the window used for rejection. The default `None` uses the full epoch.

## Example

```python
epochs = mne.Epochs(
    raw, events, event_id,
    tmin=-1.0, tmax=2.0,
    baseline=None,              # see note below
    reject=dict(eeg=150e-6),
    reject_tmin=-0.2, reject_tmax=0.8,
    preload=True,
)
```

Epochs are only dropped for artifacts inside -0.2 to 0.8 s. The padding is kept.

## Caveat

The padding is not artifact-free. A large artifact at the edges can leak into the wavelet or multitaper estimate, because the time-frequency window around each sample extends into the padding. Wavelet length grows as frequency drops, so low frequencies are the most exposed. This is a trade-off, and a forum thread asking this same question says there is no clear right or wrong approach. The reply suggests removing noisy epochs based on the whole window. See [the forum discussion](https://mne.discourse.group/t/using-reject-tmin-tmax-to-ignore-edge-artifacts-in-long-epochs-for-tfr/11631).

## Practical middle ground

- Set `reject_tmin` and `reject_tmax` to the window of interest plus about half the longest wavelet. For example, at 6 Hz with `n_cycles=3`, the wavelet is about 0.5 s long, so pad by about 0.25 s on each side.
- Alternatively, reject on the full epoch but with a looser threshold. You can also use [autoreject](http://autoreject.github.io/).
- Compute the TFR on the long epochs, then crop with `tfr.crop(-0.2, 0.8)`.
- If you use `baseline=(None, 0)`, the baseline then runs from -1 s to 0. Artifacts in the padding will then affect every sample of the epoch. Consider a baseline limited to a clean pre-stimulus interval, or apply the baseline to the TFR instead.

## Next steps
- Do you want help choosing the padding for your frequency range and `n_cycles`?
- Should I show how to compare the trial counts you keep under each rejection scheme using `epochs.plot_drop_log()`?
- Do you want to look at TFR baseline options (`mode='logratio'`, `'percent'`)?
