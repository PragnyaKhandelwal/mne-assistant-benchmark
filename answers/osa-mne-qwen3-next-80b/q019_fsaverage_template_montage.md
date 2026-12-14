When using `fsaverage` as a template without individual MRIs, you need to ensure your EEG electrode positions are correctly mapped to the `fsaverage` head model using a standard montage and a proper transformation.

First, use a standard 10-20 or 10-10 montage that matches your electrode layout (e.g., `biosemi64`, `easycap-M1`, or `standard_1020`). Load it with `mne.channels.make_standard_montage()`:

```python
montage = mne.channels.make_standard_montage('standard_1020')
raw.set_montage(montage)
```

Then, since `fsaverage` uses a head coordinate system aligned with the MNI template, you need to apply a transformation from your electrode space to `fsaverage`’s. Use `mne.coreg.fit_matched_points()` to align your digitized electrode positions to the `fsaverage` head surface:

```python
from mne.coreg import fit_matched_points
src = mne.setup_source_space('fsaverage', spacing='ico4')
trans = fit_matched_points(src[0]['rr'], montage.get_positions()['ch_pos'], scale=True)
```

Finally, plot the alignment:

```python
mne.viz.plot_alignment(raw.info, trans=trans, subject='fsaverage', subjects_dir=None, surfaces='head')
```

If electrodes still misalign, verify your montage name matches the electrode names in your data, and ensure no coordinate system mismatch (e.g., RAS vs. LPS). You may also need to manually adjust the `trans` matrix if the fit is poor.

For more details, see: [Source alignment and coordinate frames](https://mne.tools/stable/auto_tutorials/forward/20_source_alignment.html).

**Follow-up suggestions:**
1. What EEG system and electrode layout are you using? (e.g., BioSemi, EGI, etc.)
2. Have you verified that your channel names exactly match the montage’s expected names?
3. Are you using a 10-20 or 10-10 system? This affects which montage to choose.
