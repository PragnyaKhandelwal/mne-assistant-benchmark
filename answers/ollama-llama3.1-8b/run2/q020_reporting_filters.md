It looks like you're working with EEG data and using the `raw.plot()` function from MNE-Python to visualize your data. The order of the Butterworth filter is indeed 16th-order, but you applied a band-pass filter with a low cutoff frequency of 0.1 Hz and a high cutoff frequency of 40 Hz using the `raw.filter()` function.

To report the filter settings accurately, you should mention both the type of filter (Butterworth) and the specific parameters you used. In this case, you should report the following:

* Filter type: 16th-order Butterworth
* Filter order: 16
* Low cutoff frequency: 0.1 Hz
* High cutoff frequency: 40 Hz

You can find these parameters in the following places:

* The `order` parameter is not explicitly shown in the `raw.plot()` function, but you can find it in the filter design documentation or by looking at the MNE-Python source code.
* The `lowcut` and `highcut` parameters are the ones you used in the `raw.filter()` function, which correspond to the low and high cutoff frequencies, respectively.

Here's an example of how you could report the filter settings in your paper:
```
The data were filtered using a 16th-order Butterworth band-pass filter with a low cutoff frequency of 0.1 Hz and a high cutoff frequency of 40 Hz.
```
I hope this helps! Let me know if you have any further questions.
