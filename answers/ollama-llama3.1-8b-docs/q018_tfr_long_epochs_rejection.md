Based on the documentation, it seems like you should reject only within your window of interest, but it's not entirely clear.

The `reject_tmin` and `reject_tmax` parameters are used to constrain the time period used for estimation of signal quality, but they are used in conjunction with both the `reject` and `flat` parameters.

If you want to reject only within your window of interest, you can set `reject_tmin` and `reject_tmax` to the start and end of your window, respectively. For example:

```python
reject = dict(grad=4000e-13,  # unit: T / m (gradiometers)
              mag=4e-12,      # unit: T (magnetometers)
              eeg=40e-6,      # unit: V (EEG channels)
              eog=250e-6      # unit: V (EOG channels)
              )

reject_tmin = -0.2
reject_tmax = 0.8
```

However, the documentation also mentions that "rejection is based on a signal difference calculated for each channel separately, applying baseline correction does not affect the rejection procedure, as the difference will be preserved."

So, it's not entirely clear whether rejecting only within your window of interest will preserve the differences between the baseline and the signal, or whether it will affect the rejection procedure.

To be safe, you could try both options and compare the results to see which one works better for your specific use case.
