## Load the individual evoked files  
```python
import mne
evokeds = [mne.read_evoked(fname) for fname in fnames]   # reads each -ave.fif file[1]
```  
`mne.read_evoked` returns an `Evoked` object for each participant.

## Compute the grand average  
```python
grand_avg = mne.grand_average(evokeds, interpolate_bads=True)  # combine across participants[2]
```  
`grand_average` interpolates bad channels (or you can set `drop_bads=True`/`False`) and stores the number of subjects in `grand_avg.nave`.

## Optional next steps  
* Visualise the result: `grand_avg.plot()`  
* Save to disk for later use: `grand_avg.save('grand_average-ave.fif')`  
* Verify channel consistency across subjects before averaging (e.g., `mne.channels.make_standard_montage`).

**Follow‑up ideas**  
1. Plot the grand‑average topographies for specific time points.  
2. Run statistical comparisons against a baseline using `grand_avg` and `mne.stats`.  
3. Export the data to a CSV or MATLAB file for downstream analysis.
