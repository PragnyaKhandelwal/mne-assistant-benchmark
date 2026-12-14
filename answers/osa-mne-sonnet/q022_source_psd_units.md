With dSPM, the PSD has no physical unit, so label the y-axis "arbitrary units" (a.u.).

## Why it's unitless
The docstring says the function computes a multitaper PSD of the source estimate. It accepts `method` as "MNE" | "dSPM" | "sLORETA" | "eLORETA", and dSPM is the default.[1] dSPM values are noise-normalized, which makes them statistical-like quantities. A PSD of those values is therefore not in physical units.

A forum thread on this exact question gives the same answer. The accepted reply says a unit depends on the inverse operator and method you use.[1] It says dSPM has no unit, while plain MNE would give nAm²/Hz. The thread is here: [Understanding the unit and outputs of compute_source_psd_epochs()](https://mne.discourse.group/t/understanding-the-unit-and-outputs-of-compute-source-psd-epochs/4358). I haven't verified the nAm²/Hz figure against the code, so check it before you rely on it.

## Practical suggestion
- **dSPM (or sLORETA):** label the axis "Power (a.u./Hz)" or "dSPM power (a.u.)". I'm less sure of the "/Hz" part for dSPM, so a plain "a.u." is safer.
- **If you need physical units:** use `method="MNE"` and label the axis "Power (nAm²/Hz)". Check the scaling first, because the docstring doesn't state units.

```python
stcs = mne.minimum_norm.compute_source_psd_epochs(
    epochs, inv, lambda2=1/9., method="MNE", fmin=1, fmax=40)
```

## Next steps
- Do you need absolute power, or only relative comparisons across conditions or bands? Relative comparisons are fine with dSPM.
- I can look up how MNE's `apply_inverse` scales each method's output.
- I can also show how to average the per-epoch PSDs or restrict them to a label.
