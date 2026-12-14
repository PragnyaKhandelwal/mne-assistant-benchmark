## Read the status channel as a stim channel

MNE’s BDF reader automatically treats channels named `Status` or `Trigger` (case-insensitive) as stim channels when `stim_channel='auto'`; if your file uses another label, pass that exact channel name.[1] Then extract transitions with `find_events`:

```python
raw = mne.io.read_raw_bdf("recording.bdf", stim_channel="Status", preload=True)
events = mne.find_events(raw, stim_channel="Status", consecutive=True)
```

`consecutive=True` lets MNE detect a new event when the status value changes directly from one nonzero value to another; the default only detects transitions to or from zero.[2] Check the resulting codes with `np.unique(events[:, 2])` and map them to your experimental conditions.

## If the codes look wrong

If the channel has a different name, check `raw.ch_names` and use that name in both calls. If extracted codes include unwanted status bits, and your acquisition’s trigger layout confirms the trigger bits are the lower 16 bits, you can mask them during extraction: `mne.find_events(raw, stim_channel="Status", mask=0xFFFF)`. Don’t apply that mask blindly—the correct bit mask depends on how the recording system encoded triggers.

The event array’s first column is the sample index, and its third column is the event code.[2] The BDF reader is `mne.io.read_raw_bdf`; BDF is BioSemi’s 24-bit variant of EDF.[1][3]

If you share a few values from the status channel or `events[:, 2]`, I can help determine whether a mask or different transition setting is needed.
