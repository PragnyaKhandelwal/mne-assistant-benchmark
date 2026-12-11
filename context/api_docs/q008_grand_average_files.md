<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.read_evokeds(fname: pathlib.Path | str, condition: int | str | list[int] | list[str] | None = None, baseline: tuple[float | None, float | None] | None = None, kind: str = 'average', proj: bool = True, allow_maxshield: bool | str = False, verbose: bool | str | int | None = None) -> list[mne.evoked.Evoked] | mne.evoked.Evoked

Read evoked dataset(s).

Parameters
----------
fname : path-like
    The filename, which should end with ``-ave.fif`` or ``-ave.fif.gz``.
condition : int | str | list of int | list of str | None
    The index or list of indices of the evoked dataset to read. FIF files
    can contain multiple datasets. If None, all datasets are returned as a
    list.

baseline : None | tuple of length 2
    The time interval to consider as "baseline" when applying baseline
    correction. If ``None``, do not apply baseline correction.
    If a tuple ``(a, b)``, the interval is between ``a`` and ``b``
    (in seconds), including the endpoints.
    If ``a`` is ``None``, the **beginning** of the data is used; and if ``b``
    is ``None``, it is set to the **end** of the data.
    If ``(None, None)``, the entire time interval is used.

    .. note::
        The baseline ``(a, b)`` includes both endpoints, i.e. all timepoints ``t``
        such that ``a <= t <= b``.

    Correction is applied **to each channel individually** in the following
    way:

    1. Calculate the mean signal of the baseline period.
    2. Subtract this mean from the **entire** ``Evoked``.

    If ``None`` (default), do not apply baseline correction.

    .. note:: Note that if the read  `~mne.Evoked` objects have already
              been baseline-corrected, the data retrieved from disk will
              **always** be baseline-corrected (in fact, only the
              baseline-corrected version of the data will be saved, so
              there is no way to undo this procedure). Only **after** the
              data has been loaded, a custom (additional) baseline
              correction **may** be optionally applied by passing a tuple
              here. Passing ``None`` will **not** remove an existing
              baseline correction, but merely omit the optional, additional
              baseline correction.
kind : str
    Either ``'average'`` or ``'standard_error'``, the type of data to read.
proj : bool
    If False, available projectors won't be applied to the data.
allow_maxshield : bool | str
    If True, allow loading of data that has been recorded with internal
    active compensation (MaxShield). Data recorded with MaxShield should
    generally not be loaded directly, but should first be processed using
    SSS/tSSS to remove the compensation signals that may also affect brain
    activity. Can also be ``"yes"`` to load without eliciting a warning.

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
evoked : Evoked or list of Evoked
    The evoked dataset(s); one `~mne.Evoked` if ``condition`` is an
    integer or string; or a list of `~mne.Evoked` if ``condition`` is
    ``None`` or a list.

See Also
--------
write_evokeds

Notes
-----
.. versionchanged:: 0.23
    If the read `~mne.Evoked` objects had been baseline-corrected before
    saving, this will be reflected in their ``baseline`` attribute after
    reading.


## mne.grand_average(all_inst, interpolate_bads=True, drop_bads=True)

Make grand average of a list of Evoked, AverageTFR, or Spectrum data.

For :class:`mne.Evoked` data, the function interpolates bad channels based on the
``interpolate_bads`` parameter. If ``interpolate_bads`` is True, the grand average
file will contain good channels and the bad channels interpolated from the good
MEG/EEG channels.
For :class:`mne.time_frequency.AverageTFR` and :class:`mne.time_frequency.Spectrum`
data, the function takes the subset of channels not marked as bad in any of the
instances.

The ``grand_average.nave`` attribute will be equal to the number of datasets used to
calculate the grand average.

.. note:: A grand average evoked should not be used for source localization.

Parameters
----------
all_inst : list of Evoked, AverageTFR or Spectrum
    The datasets.

    .. versionchanged:: 1.10.0
        Added support for :class:`~mne.time_frequency.Spectrum` objects.

interpolate_bads : bool
    If True, bad MEG and EEG channels are interpolated. Ignored for
    :class:`~mne.time_frequency.AverageTFR` and
    :class:`~mne.time_frequency.Spectrum` data.
drop_bads : bool
    If True, drop all bad channels marked as bad in any data set. If neither
    ``interpolate_bads`` nor ``drop_bads`` is `True`, in the output file, every
    channel marked as bad in at least one of the input files will be marked as bad,
    but no interpolation or dropping will be performed.

Returns
-------
grand_average : Evoked | AverageTFR | Spectrum
    The grand average data. Same type as input.

Notes
-----
Aggregating multitaper TFR datasets with a taper dimension such as for complex or
phase data is not supported.

.. versionadded:: 0.11.0
