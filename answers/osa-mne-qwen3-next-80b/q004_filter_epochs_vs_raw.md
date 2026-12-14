Yes, you should filter the epochs directly after they are created, as this is the standard and recommended approach in MNE-Python. Filtering at the epoch level ensures that you preserve the time-locking to events while removing unwanted frequency components.

Filtering before epoching (on `Raw`) is also valid and often preferred for noise reduction, but filtering after epoching is perfectly acceptable — especially if you want to apply different filters to different event types or avoid edge artifacts from long continuous recordings.

Here’s how to apply a 1–40 Hz band-pass filter to your epochs:

```python
epochs.filter(l_freq=1.0, h_freq=40.0)
```

This uses MNE’s default FIR filter with zero-phase delay and automatic transition bands. If you need more control (e.g., for strict phase preservation), you can specify the filter type:

```python
epochs.filter(l_freq=1.0, h_freq=40.0, method='fir', fir_window='hamming')
```

Always check your filter’s effect visually using `epochs.plot_psd()` before and after filtering to ensure you’re not introducing artifacts.

Follow-up suggestions:
1. Should I filter before or after ICA artifact removal?  
2. How do I check for filter-induced edge artifacts in my epochs?  
3. Is it better to use `l_freq=0.1` instead of `1.0` for ERP studies?
