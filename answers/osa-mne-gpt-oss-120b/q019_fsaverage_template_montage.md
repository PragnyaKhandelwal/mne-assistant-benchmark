## Montage to use
- Load the built‑in 10‑20 montage (or the denser 10‑05 version) with  
  ```python
  montage = mne.channels.make_standard_montage('standard_1020')
  ```  
  `make_standard_montage` reads a generic standard montage shipped with MNE‑Python.[1]  
- You can list all available names via `mne.channels.get_builtin_montages()`.[2]

## Transformation for a template head
- Because you are using the **fsaverage** template, you need a head‑to‑MRI transform that maps the digitized EEG positions (in head space) onto the fsaverage MRI (MNI space).  
- The easiest way is to let MNE estimate the fiducials from the fsaverage template and compute the native‑head transform:  

  ```python
  # add MNI‑space fiducials to the montage
  montage = mne.channels.add_estimated_fiducials(montage, subject='fsaverage')
  # compute the head‑>MRI transform (returns a Transform object)
  trans = mne.coreg.estimate_head_mri_t('fsaverage')
  ```

  `add_estimated_fiducials` estimates LPA, RPA and nasion from the fsaverage subject; `estimate_head_mri_t` builds the head‑MRI transform using those fiducials.[3][4]

## Typical workflow (≈5 lines)

```python
import mne
# 1. fetch the fsaverage files (once)
fs_dir = mne.datasets.fetch_fsaverage(verbose=False)   #[5]

# 2. load your EEG data (Raw, Epochs, …) and set the montage
raw = mne.io.read_raw_fif('my_eeg_raw.fif')
montage = mne.channels.make_standard_montage('standard_1020')
raw.set_montage(montage)                               #[6]

# 3. add template fiducials and compute the transform
montage = mne.channels.add_estimated_fiducials(montage,
                                               subject='fsaverage')
trans = mne.coreg.estimate_head_mri_t('fsaverage')    #[4]

# 4. visualise alignment on the template head
mne.viz.plot_alignment(raw.info, trans=trans,
                       subject='fsaverage', show_axes=True)  #[7]
```

## Why this works
- The standard 10‑20 montage is defined in **head** coordinates (meters).  
- `add_estimated_fiducials` injects the fsaverage MNI fiducials, allowing `compute_native_head_t` (internally used by `estimate_head_mri_t`) to derive the correct head‑>MRI matrix.  
- Passing `trans='fsaverage'` (or the `Transform` object) to `plot_alignment` aligns the electrodes with the fsaverage scalp surface.[7]

## Next steps you might try
1. **Project electrodes onto the scalp** – use `mne.channels.project_onto_scalp` with the fsaverage BEM if you need projected positions for forward modeling.[8]  
2. **Create a source space** – `mne.setup_source_space('fsaverage', spacing='oct6')` and then compute the forward solution with `mne.make_forward_solution`.  
3. **Check coregistration quality** – open the GUI (`mne.gui.coregistration`) to manually fine‑tune the alignment if needed.  

Feel free to ask for a minimal reproducible script or help with the forward model!
