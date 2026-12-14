Yes, you can restrict artifact rejection to your window of interest using `reject_tmin` and `reject_tmax` in `mne.Epochs` to avoid rejecting trials due to edge artifacts outside your analysis window. This allows you to keep more trials while still rejecting bad segments within your region of interest (e.g., -0.2 to 0.8 s).

```python
epochs = mne.Epochs(raw, events, tmin=-1, tmax=2, reject_tmin=-0.2, reject_tmax=0.8, reject=reject_dict)
```

This approach is supported in MNE-Python and is recommended when your artifact rejection thresholds are too strict for the full epoch duration but valid within your target window. It preserves statistical power by retaining trials with artifacts only outside your window of analysis.

For more details, see: [Epochs rejection with custom time windows](https://mne.tools/stable/auto_tutorials/epochs/10_epochs_overview.html).

Would you like help setting up appropriate rejection thresholds for your data type (EEG/MEG)? Or are you also considering using autoreject for automated threshold selection?
