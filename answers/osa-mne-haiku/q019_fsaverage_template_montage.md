Your electrodes probably don't line up because the montage coordinates aren't in fsaverage's space. The fix is to use an fsaverage-matched montage with the matching transform.

## Montage

Use an montage built for fsaverage rather than a generic one. In a forum thread, a user was advised to try setting the montage to `fsaverage_1005`.[1] That should give you electrode positions that are co-registered with the fsaverage template. Another thread notes that simply use `standard_1005` montage works.[2] I couldn't confirm the exact list of built-in names in the docs I searched, so check which names your installed version provides.

## Transformation

With an fsaverage-matched montage, the head-to-MRI transform is the fsaverage one, not an identity or a subject-specific file. The no-MRI tutorial, EEG forward operator with a template MRI, covers this workflow. Check its code for the exact `trans` value. I believe it is `trans="fsaverage"`, but I couldn't verify that string in the docs I searched.

```python
montage = mne.channels.make_standard_montage("fsaverage_1005")  # or "standard_1005"
raw.set_montage(montage)
fig = mne.viz.plot_alignment(
    raw.info, trans="fsaverage", subject="fsaverage",
    subjects_dir=subjects_dir, eeg="projected",
    surfaces="head-dense", show_axes=True, dig=True,
)
```

## Why the identity transform doesn't fix it

If you try an identity transform with a mismatched montage, the sensors will still appear misplaced. In one forum thread, a user saw this with an identity transform, and the answer was that you'll need to perform coregistration to achieve proper alignment.[3] Or – and that's the easier approach if you don't have measured digitization points anyway – simply... (the answer was cut off in the search result).

## Follow-up questions

- Do you have digitized electrode positions, or only channel names?
- Which montage names does your installed version list? I can help you check.
- Do you want to go on to the forward model and inverse once the alignment looks right?
