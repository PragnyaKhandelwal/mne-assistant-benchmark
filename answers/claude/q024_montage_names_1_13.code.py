import mne

montage = mne.channels.make_standard_montage("standard_1020")
raw.set_montage(montage)
