The problem is likely due to not removing the pre-existing average reference projections after setting the new average reference.

To fix this, you should remove the old average reference projections before setting the new average reference. You can do this by calling `apply_proj=False` and then setting the new average reference with `ref_channels='average'` and `projection=True`.

Here's the code that leaves `raw` correctly average-referenced:

```python
raw.apply_proj = False  # Remove old average reference projections
raw.set_eeg_reference(ref_channels='average', projection=True)
```

This code first removes any pre-existing average reference projections by setting `apply_proj=False`. Then, it sets the new average reference by calling `set_eeg_reference` with `ref_channels='average'` and `projection=True`. This way, the new average reference is applied without adding any new projections.
