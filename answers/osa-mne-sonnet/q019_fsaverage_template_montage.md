## Likely cause

The electrodes probably don't line up because of the montage, the `trans`, or both:

- **Transformation:** If you use `trans=None` or an identity transform, the electrodes will appear inside or outside the head. Use the built-in transform instead: `trans` can be `'fsaverage'` to use the built-in fsaverage transformation.[1]
- **Montage:** A forum answer for this situation says to simply use the `standard_1005` montage with fsaverage. Only some template montages are in the fsaverage MRI space (this is from the forum thread, paraphrased).[1] Other layouts, such as the BioSemi layout, are not guaranteed to match.

## Suggested snippet

```python
import mne
from mne.datasets import fetch_fsaverage

fs_dir = fetch_fsaverage()
subjects_dir = fs_dir.parent

montage = mne.channels.make_standard_montage("standard_1005")
raw.set_montage(montage, match_case=False)  # channel names must match

mne.viz.plot_alignment(
    raw.info, trans="fsaverage", subject="fsaverage",
    subjects_dir=subjects_dir, surfaces=["head", "brain"],
    eeg=["original", "projected"], coord_frame="mri",
)
```

You can then pass the same `trans="fsaverage"` to `mne.make_forward_solution`. Use the fsaverage `src` and `bem` files that `fetch_fsaverage` downloads.

## Things to check

- Channel names must match the montage. Rename them or use `match_case=False` if the case differs.
- Don't call `set_montage` with a montage that has no fiducials and then supply your own `trans`. Keep the built-in `'fsaverage'` transform.

## Related discussions

- [Misaligned sensor locations (EEG) when plotting sensors on fsaverage](https://mne.discourse.group/t/misaligned-sensor-locations-eeg-when-plotting-sensors-on-fsaverage/8670)
- [Adapt electrode montage to fsaverage head model](https://mne.discourse.group/t/adapt-electrode-montage-to-fsaverage-head-model/6545)
- [Wrong alignment between layout biosemi64 and MRI template](https://mne.discourse.group/t/wrong-alignment-between-layout-biosemi64-and-mri-template/2391)

I only checked these against forum summaries and the `make_forward_solution` docstring. I didn't run it on 1.13.

## Next steps

- Tell me which cap or montage you recorded with, and I can check name compatibility.
- Share your `plot_alignment` call if it's still off.
- I can walk through building the fsaverage forward and inverse solution next.
