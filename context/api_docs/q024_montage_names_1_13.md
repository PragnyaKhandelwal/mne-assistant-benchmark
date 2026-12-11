<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.channels.make_standard_montage(kind, head_size='auto')

Read a generic (built-in) standard montage that ships with MNE-Python.

Parameters
----------
kind : str
    The name of the montage to use.

    .. note::
        You can retrieve the names of all
        built-in montages via :func:`mne.channels.get_builtin_montages`.
head_size : float | None | str
    The head size (radius, in meters) to use for spherical montages.
    Can be None to not scale the read sizes. ``'auto'`` (default) will
    use 95mm for all montages except the ``'fsaverage*'``,
    ``'colin27*'``, ``'mgh*'``, and ``'artinis*'``, which are already in
    fsaverage's MRI coordinates (same as MNI).

Returns
-------
montage : instance of DigMontage
    The montage.

See Also
--------
get_builtin_montages
make_dig_montage
read_custom_montage

Notes
-----
Individualized (digitized) electrode positions should be read in using
:func:`read_dig_captrak`, :func:`read_dig_curry`,
:func:`read_dig_egi`, :func:`read_dig_fif`, :func:`read_dig_polhemus_isotrak`,
:func:`read_dig_hpts`, or manually made with :func:`make_dig_montage`.

.. versionadded:: 0.19.0


## mne.io.Raw.set_montage(self, montage, match_case=True, match_alias=False, on_missing='raise', verbose=None)

Set EEG/sEEG/ECoG/DBS/fNIRS channel positions and digitization points.

Parameters
----------

montage : None | str | DigMontage
    A montage containing channel positions. If a string or
    :class:`~mne.channels.DigMontage` is
    specified, the existing channel information will be updated with the
    channel positions from the montage. Valid strings are the names of the
    built-in montages that ship with MNE-Python; you can list those via
    :func:`mne.channels.get_builtin_montages`.
    If ``None`` (default), the channel positions will be removed from the
    :class:`~mne.Info`.

match_case : bool
    If True (default), channel name matching will be case sensitive.

    .. versionadded:: 0.20

match_alias : bool | dict
    Whether to use a lookup table to match unrecognized channel location names
    to their known aliases. If True, uses the mapping in
    ``mne.io.constants.CHANNEL_LOC_ALIASES``. If a :class:`dict` is passed, it
    will be used instead, and should map from non-standard channel names to
    names in the specified ``montage``. Default is ``False``.

    .. versionadded:: 0.23

on_missing : 'raise' | 'warn' | 'ignore'
    Can be ``'raise'`` (default) to raise an error, ``'warn'`` to emit a
    warning, or ``'ignore'`` to ignore when channels have missing coordinates.

    .. versionadded:: 0.20.1

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
inst : same type as the input data
    The instance, modified in-place.

See Also
--------
mne.channels.make_standard_montage
mne.channels.make_dig_montage
mne.channels.read_custom_montage

Notes
-----
.. warning::
    Only EEG/sEEG/ECoG/DBS/fNIRS channels can have their positions set using
    a montage. Other channel types (e.g., MEG channels) should have
    their positions defined properly using their data reading
    functions.
.. warning::
    Applying a montage will only set locations of channels that exist
    at the time it is applied. This means when
    :ref:`re-referencing <tut-set-eeg-ref>`
    make sure to apply the montage only after calling
    :func:`mne.add_reference_channels`
