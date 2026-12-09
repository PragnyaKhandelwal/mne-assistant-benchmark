When you manually annotate bad segments of continuous data in your resting-state pipeline using MNE-Python, these annotated segments are typically not excluded automatically during subsequent analyses such as computing covariance, epochs, or source estimates. Instead, you need to explicitly exclude these segments from your analysis.

Here's how you can do it:

1. **Load Your Data**: First, load your continuous data and apply the manual annotations.

2. **Create Annotations**: Ensure your annotations are in a format that MNE-Python can recognize. Typically, these are created using `mne.Annotations` or by loading annotations from a file.

3. **Create Epochs**: When creating epochs, you can exclude bad segments by passing the annotations to the `Epochs` constructor.

4. **Compute Covariance**: When computing covariance, you can exclude bad epochs by passing the `epochs` object to the `mne.compute_covariance` function.

5. **Source Estimates**: When computing source estimates, you can exclude bad epochs by passing the `epochs` object to the relevant function (e.g., `mne.minimum_norm.make_inverse_operator` and `mne.minimum_norm.apply_inverse`).

Here's an example of how you might exclude bad segments during epoch creation:

```python
import mne
from mne.io import read_raw_fif
from mne.preprocessing import ICA
from mne.epochs import Epochs

# Load your data
raw = read_raw_fif('your_data.fif')

# Apply manual annotations (if they are in a file, load them)
annotations = mne.read_annotations('your_annotations.fif')

# Exclude bad segments during epoch creation
events = mne.find_events(raw)
epochs = Epochs(raw, events, tmin=-2, tmax=2, baseline=(None, 0), reject_by_annotation='omit', annotations=annotations)

# Compute covariance
cov = mne.compute_covariance(epochs)

# Source Estimates
inverse_operator = mne.minimum_norm.make_inverse_operator(epochs.info, forward, cov, reg=0.05)
stc = mne.minimum_norm.apply_inverse(epochs, inverse_operator, method='MNE', pick_ori='normal')
```

In this example:
- `annotations` contains your manually annotated bad segments.
- `epochs` is created by excluding bad segments using `reject_by_annotation='omit'`.
- `cov` and `stc` are computed using the `epochs` object, which excludes the bad segments.

By explicitly handling the exclusion of bad segments during each step of your analysis, you ensure that your results are accurate and representative of the good data only.
