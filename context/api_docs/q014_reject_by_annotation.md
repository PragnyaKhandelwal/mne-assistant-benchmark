<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.io.Raw.get_data(self, picks: str | numpy.ndarray | slice | None = None, start: int = 0, stop: int | None = None, reject_by_annotation: Optional[Literal['omit', 'NaN']] = None, return_times: bool = False, units: str | dict | None = None, *, exclude: Union[list[str], Literal['bads'], tuple] = (), tmin: int | float | None = None, tmax: int | float | None = None, verbose: bool | str | int | None = None) -> numpy.ndarray | tuple

Get data in the given range.

Parameters
----------
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick all channels. Bad channels 
    are included by default. Note that channels in ``info['bads']`` *will be 
    included* if their names or indices are explicitly provided.
start : int
    The first sample to include. Defaults to 0.
stop : int | None
    End sample (first not to include). If None (default), the end of
    the data is  used.
reject_by_annotation : None | 'omit' | 'NaN'
    Whether to reject by annotation. If None (default), no rejection is
    done. If 'omit', segments annotated with description starting with
    'bad' are omitted. If 'NaN', the bad samples are filled with NaNs.
return_times : bool
    Whether to return times as well. Defaults to False.

units : str | dict | None
    Specify the unit(s) that the data should be returned in. If
    ``None`` (default), the data is returned in the
    channel-type-specific default units, which are SI units (see
    :ref:`units` and :term:`data channels`). If a string, must be a
    sub-multiple of SI units that will be used to scale the data from
    all channels of the type associated with that unit. This only works
    if the data contains one channel type that has a unit (unitless
    channel types are left unchanged). For example if there are only
    EEG and STIM channels, ``units='uV'`` will scale EEG channels to
    micro-Volts while STIM channels will be unchanged. Finally, if a
    dictionary is provided, keys must be channel types, and values must
    be units to scale the data of that channel type to. For example
    ``dict(grad='fT/cm', mag='fT')`` will scale the corresponding types
    accordingly, but all other channel types will remain in their
    channel-type-specific default unit.
exclude : list[str] | Literal["bads"]
    Channels to exclude. If ``'bads'``, channels in ``info['bads']`` are
    excluded; pass an empty list or tuple (the default) to include all
    channels. Note: ``exclude`` is currently only applied when ``picks``
    is not ``None``; it is ignored when ``picks=None`` (to be fixed in a
    future release).

    .. versionadded:: 1.13
tmin : int | float | None
    Start time of data to get in seconds. The ``tmin`` parameter is
    ignored if the ``start`` parameter is bigger than 0.

    .. versionadded:: 0.24.0
tmax : int | float | None
    End time of data to get in seconds. The ``tmax`` parameter is
    ignored if the ``stop`` parameter is defined.

    .. versionadded:: 0.24.0

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
data : ndarray, shape (n_channels, n_times)
    Copy of the data in the given range.
times : ndarray, shape (n_times,)
    Times associated with the data samples. Only returned if
    return_times=True.

Notes
-----
.. versionadded:: 0.14.0
