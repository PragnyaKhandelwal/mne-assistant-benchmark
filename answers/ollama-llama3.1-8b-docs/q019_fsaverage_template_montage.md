Based on the documentation, I would recommend the following:

* Use the `fsaverage` montage, as it is already in the same MRI coordinates as the MNI (MNI152) space, which is what the fsaverage template is based on.
* Set `head_size` to `'auto'`, which will use 95mm for the montage, as this is the default for fsaverage and other templates that are already in MRI coordinates.

So, your code would look like this:

```python
from mne.channels import make_standard_montage

montage = make_standard_montage(kind='fsaverage', head_size='auto')
```

This should ensure that the electrodes align properly with the head in the alignment plot.

Note that you don't need to apply any additional transformations, as the fsaverage montage is already in the correct space.
