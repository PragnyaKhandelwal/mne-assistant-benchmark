To detect and exclude muscle artifacts from your epochs, use **autoreject** or **ICA** to identify and remove contaminated epochs. Here’s a focused approach using `autoreject`:

```python
import autoreject

# Create epochs
epochs = mne.Epochs(raw, events, tmin=-0.2, tmax=0.5, preload=True)

# Use autoreject to detect and repair bad epochs
ar = autoreject.AutoReject()
epochs_clean = ar.fit_transform(epochs)
```

`autoreject` automatically identifies epochs with high amplitude or variance (common in muscle artifacts) and either rejects them or interpolates bad channels. You can inspect which epochs were dropped using `epochs_clean.drop_log`.

For more control, combine this with ICA to remove persistent muscle components before epoching:  
`search_mne_code_docs(query="ICA")` for details on component labeling.

Follow up with:
1. Should I use ICA first, then autoreject, or just autoreject?
2. Do you want to visualize the rejected epochs to confirm muscle artifacts?
3. Are your electrodes properly referenced (e.g., average or REST)?
