To re-reference your EEG data to the average reference in MNE-Python, use the `set_eeg_reference()` method on your `Raw` object. This modifies the data in-place and updates the reference information in `raw.info`.

```python
raw.set_eeg_reference('average', projection=True)
```

Setting `projection=True` adds a projection operator to `raw.info['projs']`, which is recommended if you plan to do source localization later — it ensures the average reference is properly accounted for in the forward and inverse models. You can verify the change by checking `raw.info['custom_ref_applied']` (should be `True`) and inspecting the projectors.

After this, proceed with filtering, ICA, and source modeling as usual. Note: If you later use `mne.make_forward_solution()`, ensure the reference is consistent with your BEM model and source space setup.

For more details, see: [Setting the EEG reference](https://mne.tools/stable/auto_tutorials/preprocessing/55_setting_eeg_reference.html).

Would you like help verifying that the reference was applied correctly, or integrating this into a full source localization pipeline?
