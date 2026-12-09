To re-reference your EEG data to the average reference, you can use the `re_reference` method provided by the `mne` library in Python. The `re_reference` method allows you to change the referencing scheme of the data to a different one.

Here's how you can re-reference your data to the average reference:

```python
import mne

# assuming 'raw' is your MNE-Python raw object
raw = ...  # your EEG data in an MNE-Python raw object

# Re-reference to average reference
raw.re reference(picks=None, method='average', verbose=None)
```

This will re-reference your EEG data to the average reference.

However, please note that `re_reference` has been deprecated since MNE-Python 0.22.0 and is expected to be removed in a future version. You should use `re.reference` instead (note the camel case for the new method name). If you're using MNE-Python 0.22.0 or later, you should use the following code:

```python
raw = raw.set_eeg_reference(ref_channels='average')
```

This will achieve the same result as re-referencing to the average reference.

Make sure you check the version of the `mne` library you're using to ensure compatibility with these methods.

### Example Use Case

For example, let's assume you have an `MNERaw` object called `raw` that contains your EEG data, and you want to apply the average reference re-referencing scheme:

```python
import mne

# Assuming 'raw' is your MNE-Python raw object
raw = ...  # your EEG data in an MNE-Python raw object

# Re-reference to average reference
raw = raw.set_eeg_reference(ref_channels='average')
```

This will re-reference your EEG data to the average reference.
