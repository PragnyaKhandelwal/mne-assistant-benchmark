## Recommended for dSPM

Add an average-reference **projector** to `raw`:

```python
raw.set_eeg_reference("average", projection=True)
```

This modifies `raw` by adding the projector; it does **not** immediately subtract the average from the stored data. MNE recommends this approach for source modeling, and the projector can adapt if channels are later dropped.[1] Bad EEG channels are excluded from the average.[1]

If you instead want to apply the reference directly to the data now, use `projection=False`; for inverse imaging, the projector approach is recommended.[2][1]

I can also show how to check that the projector was added, or how to set up the EEG forward and dSPM steps.
