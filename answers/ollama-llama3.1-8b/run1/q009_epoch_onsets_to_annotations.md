You can use the `annotations` attribute of the MNE-Python `Raw` object to add annotations. Here is how you can do it:

```python
# Assume raw and epochs are already loaded and cleaned
for i, epoch in enumerate(epochs):
    raw.annotations.append(
        MNE.Annotations(
            orig_time=epoch.times[0],
            description='kept',
            used=True  # Make sure to mark it as used
        )
    )
```

This code loops over each epoch in `epochs` and adds an annotation to `raw` at the time when the epoch starts. The `used=True` argument ensures that the annotation is marked as used, meaning it's actually an annotation and not a warning or a bad channel. 

Note that the `times` attribute of an epoch is a numpy array with shape `(1, )` where the only element is the start time of the epoch. Therefore, we use `[0]` to get the start time.

This will modify `raw` in place.
