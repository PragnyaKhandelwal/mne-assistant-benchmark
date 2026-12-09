You can use the `annotations` attribute of the `raw` object to add new annotations. Here's how you can do it:

```python
import mne

# assume raw and epochs are defined here

# iterate over the epochs and add annotations to the raw object
for i, epoch in enumerate(epochs):
    raw.annotations.append(
        start=epoch['onset'],  # onset of the epoch
        end=epoch['onset'] + epoch['duration'],  # end of the epoch
        description='kept'  # description for the annotation
    )
```

This will modify the `raw` object in place, adding new annotations at the start of each kept epoch. 

Note that this will add a new annotation for each epoch, so if an epoch was dropped, it will not have an annotation. If you want to mark the epochs that were dropped as well, you can do something like this:

```python
import mne

# assume raw and epochs are defined here

# iterate over the epochs and add annotations to the raw object
for i, epoch in enumerate(epochs):
    if epoch['completed']:  # only add annotation if epoch is complete
        raw.annotations.append(
            start=epoch['onset'],  # onset of the epoch
            end=epoch['onset'] + epoch['duration'],  # end of the epoch
            description='kept'  # description for the annotation
        )
    else:
        raw.annotations.append(
            start=epoch['onset'],  # onset of the epoch
            end=epoch['onset'] + epoch['duration'],  # end of the epoch
            description='dropped'  # description for the annotation
        )
```
