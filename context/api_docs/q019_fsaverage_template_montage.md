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
