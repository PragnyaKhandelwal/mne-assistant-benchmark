**Short answer:** With `adjacency=None`, sensors are not clustered by scalp neighborhood, so this is usually not OK for sensor data.

## How clusters form

Your array has channels as the last dimension, so the function connects each channel to its neighbors in array order. Per the docstring, if ``None``, a regular lattice adjacency is assumed, connecting each spatial location to its neighbor(s) along the last dimension of ``X``.[1] Samples that pass the cluster-forming threshold are grouped when they are connected in this lattice. The docstring doesn't say how the time axis is linked in this case, so I couldn't verify that detail.

## Why it's a problem

The docstring itself says this is rarely appropriate for sensor or source space data, because the order of channels or vertices in the array does not reflect which ones are spatial neighbors.[1] Two electrodes that are consecutive in your channel list may be on opposite sides of the head. A spatial cluster could then join unrelated sensors, which makes cluster extent and location hard to interpret.

## Fix

Build an adjacency from the sensor layout and make sure its channel order matches your array:

```python
from mne.channels import find_ch_adjacency

adjacency, ch_names = find_ch_adjacency(epochs.info, ch_type='eeg')
# Reorder your data so its channel axis matches ch_names before testing.
```

If a template is not found, the adjacency matrix is computed using Delaunay triangulation based on 2D sensor locations.[2] The same source warns that this may yield partially unexpected results (e.g., include unwanted edges between non-adjacent sensors), so check the result with `mne.viz.plot_ch_adjacency`.[2]

If you deliberately want no spatial clustering, `adjacency=False` treats each location as independent and unconnected.[1]

Also confirm that `X` holds the per-subject condition differences, since this is a one-sample test.

## Follow-up options
- Should I check how `find_ch_adjacency` handles your montage, or whether a built-in template exists for it?
- Do you want help choosing `threshold` (cluster-forming) or switching to TFCE?
