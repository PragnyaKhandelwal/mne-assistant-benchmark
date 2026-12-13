Yes, you should consider using the `reject_tmin` and `reject_tmax` parameters to apply rejection criteria only within your window of interest (-0.2 to 0.8 seconds). This approach helps to reduce the impact of artifacts near the edges of the epoch on your analysis. Here's how you can modify your `mne.Epochs` call to achieve this:

```python
epochs = mne.Epochs(raw, events, event_id, tmin=-1, tmax=2, baseline=(None, 0),
                    reject=None, flat=None, proj=True, decim=1,
                    reject_tmin=-0.2, reject_tmax=0.8, verbose='WARNING')
```

In this example, `reject_tmin` and `reject_tmax` are set to `-0.2` and `0.8` respectively, which means that rejection will be applied only within the time window of interest (-0.2 to 0.8 seconds). This should help to preserve more trials and improve the quality of your time-frequency analysis.
