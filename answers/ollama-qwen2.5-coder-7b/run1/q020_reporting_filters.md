When reporting filter settings in a paper, it's important to include details that accurately reflect the filtering process applied to your data. Based on the information you provided, you filtered your data using the `raw.filter(0.1, 40)` method. However, the filter type mentioned in `raw.plot()` is a 16th-order Butterworth filter.

Here are the key parameters you should report:

1. **Lowcut Frequency**: 0.1 Hz
2. **Highcut Frequency**: 40 Hz
3. **Filter Type**: Butterworth
4. **Filter Order**: 16th-order

### Where to Find These Parameters

1. **Documentation**: Refer to the documentation of the software or library you are using (e.g., MNE-Python, EEGLAB) to understand how the `raw.filter` function works and what parameters it accepts.

2. **Parameterized Function Call**: The parameters are directly specified in the function call `raw.filter(0.1, 40)`. You can see that the lowcut frequency is 0.1 Hz and the highcut frequency is 40 Hz.

3. **Software Settings**: If you are using a graphical user interface (GUI) for data processing, the filter settings are typically displayed in the software's interface. Check the filter settings in the GUI to confirm the parameters.

4. **Output of `raw.plot()`**: The `raw.plot()` function might provide additional information about the filter, but it is not always reliable for reporting. It's better to rely on the explicit parameters in the function call.

### Example of Reporting

Here is an example of how you might report the filter settings in your paper:

"The data were filtered using a 16th-order Butterworth filter with a lowcut frequency of 0.1 Hz and a highcut frequency of 40 Hz."

By including these parameters in your paper, you ensure that readers have a clear understanding of the preprocessing steps applied to your data, which is crucial for reproducibility and validation of your results.
