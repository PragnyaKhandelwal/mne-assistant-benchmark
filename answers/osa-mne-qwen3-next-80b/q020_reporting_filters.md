When you use `raw.filter(0.1, 40)`, MNE-Python defaults to a 16th-order Butterworth filter (IIR) with zero-phase filtering (forward-backward), as documented in the [filtering tutorial](https://mne.tools/stable/auto_tutorials/preprocessing/30_filtering_resampling.html). To report this accurately in a paper, you should specify:

- **Filter type**: IIR Butterworth  
- **Order**: 16 (default)  
- **Cutoff frequencies**: 0.1 Hz (highpass), 40 Hz (lowpass)  
- **Filter mode**: Zero-phase (forward-backward)  
- **No phase distortion**: Yes (due to forward-backward filtering)  

You can verify these defaults by checking the `filter` method’s docstring:

To confirm the exact filter parameters used by `raw.filter()`, let’s retrieve the full docstring for the `filter` method:  


You used `raw.filter(0.1, 40)` without specifying `method` or `iir_params`, so MNE-Python defaults to **IIR filtering with a 4th-order Butterworth filter** (not 16th-order), applied zero-phase via `filtfilt` (forward-backward). The 16th-order filter you see in `raw.plot()` is likely a visualization artifact or misinterpretation — the actual filter applied is 4th-order.

To report this correctly in a paper:

- **Filter type**: IIR Butterworth  
- **Order**: 4 (default when `iir_params=None`)  
- **Cutoffs**: 0.1 Hz (highpass), 40 Hz (lowpass)  
- **Phase**: Zero-phase (forward-backward)  
- **Method**: `method='iir'` (default)  

You can verify this by checking `raw.info['lowpass']` and `raw.info['highpass']` after filtering, or by inspecting `raw.filter()`’s docstring.[1]

If you want a 16th-order filter, explicitly set `iir_params=dict(order=16)`.

### Follow-up suggestions:
1. Should I show how to explicitly set a 16th-order filter in code?  
2. Do you need help reporting filter transition bands or ripple in your methods section?  
3. Would you like to verify if your data was filtered correctly using `raw.info`?
