To mark the remaining epochs in `raw` with annotations, you can use the `annotations` attribute of the `MneRaw` object. Here is how you can do it:

```python
raw.annotations.append([epoch_time, epoch_time + len(epoch.times), 'kept', epoch.description])
```

Here, `epoch_time` is the start time of the epoch in the original `raw`, and `epoch.description` is a string describing the epoch.

However, since you want to append this annotation for each remaining epoch, we will use a loop:

```python
for epoch in epochs:
    start_time = epoch.times[0]
    end_time = start_time + len(epoch.times)
    raw.annotations.append([start_time, end_time, 'kept', epoch.description])
```

This code assumes that `epochs` is a list of `MneEpoch` objects and `raw` is the `MneRaw` object that we want to modify.

**Note:** The `annotations` attribute of `MneRaw` is a list of tuples, where each tuple represents an annotation. Each tuple contains four elements: the start time of the annotation, the end time of the annotation, a description of the annotation, and an ID for the annotation. In this case, we are modifying the raw object in place, so `raw.annotations` will be updated with the new annotations.

You can also use the following way to modify the raw object:

```python
raw.annotations = raw.annotations + [(start_time, end_time, 'kept', epoch.description) for epoch in epochs]
```

However, be aware that modifying the `annotations` attribute directly may not trigger any events or updates that would occur if we used the `append` method.
