In MNE-Python, it's generally recommended to apply filters before epoching, but since you've already epoched your data, it's not the end of the world. Here's what you need to know:

**Why not filter after epoching?**

Filtering after epoching can lead to artifacts, especially if your data has a high sampling rate. When you filter a large number of short epochs (like yours, with a length of 0.7 s), the filter can introduce edge artifacts at the boundaries of each epoch.

**Why filter before epoching?**

Filtering before epoching ensures that the filtering process is applied uniformly across the entire recording, without creating edge artifacts. This is especially important when working with high sampling rates or long recordings.

**But I already epoched my data...**

If you've already epoched your data, you can still apply a filter, but be aware of the potential issues mentioned above. In MNE-Python, you can use the `filter` method on your epochs object. Here's the code:
```python
import mne

# assuming 'epochs' is your MNE-Epochs object
epochs.filter(l_freq=1, h_freq=40, method='fir', fir_design='firwin')
```
In this example, we're using a FIR filter (finite impulse response) with a low cutoff of 1 Hz and a high cutoff of 40 Hz. The `fir_design` parameter is set to `'firwin'`, which is a good choice for most applications.

**What about IIR filters?**

If you prefer to use an Infinite Impulse Response (IIR) filter, you can use the `method` parameter with `'iir'`. However, keep in mind that IIR filters can be more sensitive to edge artifacts, especially at high sampling rates.

**Final notes**

If possible, it's always best to filter your data before epoching. However, if you've already epoched your data, the above code should still work. Just be aware of the potential issues and consider applying additional filtering techniques, like notch filtering or more aggressive filtering, to mitigate any artifacts that may arise.
