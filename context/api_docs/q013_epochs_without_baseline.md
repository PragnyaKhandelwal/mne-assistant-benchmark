<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.Epochs(raw: 'BaseRaw', events: numpy.ndarray | None = None, event_id: int | list[int] | dict | str | list[str] | None = None, tmin: float = -0.2, tmax: float = 0.5, baseline: tuple[float | None, float | None] | None = (None, 0), picks: str | numpy.ndarray | slice | None = None, preload: bool = False, reject: dict | None = None, flat: dict | None = None, proj: Union[bool, Literal['delayed']] = True, decim: int = 1, reject_tmin: float | None = None, reject_tmax: float | None = None, detrend: int | None = None, on_missing: Literal['raise', 'warn', 'ignore'] = 'raise', reject_by_annotation: bool = True, metadata: 'DataFrame | None' = None, event_repeated: str = 'error', *, on_outside: Literal['warn', 'raise', 'ignore'] = 'warn', verbose: bool | str | int | None = None)

Epochs extracted from a Raw instance.

Parameters
----------

raw : Raw object
    An instance of `~mne.io.Raw`.

    .. note::
        If ``raw`` contains annotations, ``Epochs`` can be constructed around
        ``raw.annotations.onset``, but note that the durations of the annotations
        are ignored in this case.

events : ndarray of int, shape (n_events, 3)
    The identity and timing of experimental events, around which the epochs were
    created. See :term:`events` for more information.Events that don't match
    the events of interest as specified by ``event_id`` will be marked as
    ``IGNORED`` in the drop log.

    .. versionchanged:: 1.7
        Allow ``events=None`` to use ``raw.annotations.onset`` as the source of
        epoch times.

event_id : int | list of int | dict | str | list of str | None
    The id of the :term:`events` to consider. If dict, the keys can later be
    used to access associated :term:`events`. Example:
    dict(auditory=1, visual=3). If int, a dict will be created with the id as
    string. If a list of int, all :term:`events` with the IDs specified in the list
    are used. If a str or list of str, ``events`` must be ``None`` to use annotations
    and then the IDs must be the name(s) of the annotations to use.
    If None, all :term:`events` will be used and a dict is created
    with string integer names corresponding to the event id integers.

tmin, tmax : float
    Start and end time of the epochs in seconds, relative to the time-locked
    event. The closest or matching samples corresponding to the start and end
    time are included. Defaults to ``-0.2`` and ``0.5``, respectively.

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

    Correction is applied **to each epoch and channel individually** in the
    following way:

    1. Calculate the mean signal of the baseline period.
    2. Subtract this mean from the **entire** epoch.

    Defaults to ``(None, 0)``, i.e. beginning of the data until
    time point zero.
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick all channels. Bad channels 
    are included by default. Note that channels in ``info['bads']`` *will be 
    included* if their names or indices are explicitly provided.
preload : bool
    
    Load all epochs from disk when creating the object
    or wait before accessing each epoch (more memory
    efficient but can be slower).

reject : dict | None
    Reject epochs based on **maximum** peak-to-peak signal amplitude (PTP),
    i.e. the absolute difference between the lowest and the highest signal
    value. In each individual epoch, the PTP is calculated for every channel.
    If the PTP of any one channel exceeds the rejection threshold, the
    respective epoch will be dropped.

    The dictionary keys correspond to the different channel types; valid
    **keys** can be any channel type present in the object.

    Example::

        reject = dict(grad=4000e-13,  # unit: T / m (gradiometers)
                      mag=4e-12,      # unit: T (magnetometers)
                      eeg=40e-6,      # unit: V (EEG channels)
                      eog=250e-6      # unit: V (EOG channels)
                      )

    .. note:: Since rejection is based on a signal **difference**
              calculated for each channel separately, applying baseline
              correction does not affect the rejection procedure, as the
              difference will be preserved.

    .. note:: To constrain the time period used for estimation of signal
              quality, pass the ``reject_tmin`` and ``reject_tmax`` parameters.

    If ``reject`` is ``None`` (default), no rejection is performed.

flat : dict | None
    Reject epochs based on **minimum** peak-to-peak signal amplitude (PTP).
    Valid **keys** can be any channel type present in the object. The
    **values** are floats that set the minimum acceptable PTP. If the PTP
    is smaller than this threshold, the epoch will be dropped. If ``None``
    then no rejection is performed based on flatness of the signal.

    .. note:: To constrain the time period used for estimation of signal
              quality, pass the ``reject_tmin`` and ``reject_tmax`` parameters.

proj : bool | 'delayed'
    Apply SSP projection vectors. If proj is 'delayed' and reject is not
    None the single epochs will be projected before the rejection
    decision, but used in unprojected state if they are kept.
    This way deciding which projection vectors are good can be postponed
    to the evoked stage without resulting in lower epoch counts and
    without producing results different from early SSP application
    given comparable parameters. Note that in this case baselining,
    detrending and temporal decimation will be postponed.
    If proj is False no projections will be applied which is the
    recommended value if SSPs are not used for cleaning the data.

decim : int
    Factor by which to subsample the data.

    .. warning:: Low-pass filtering is not performed, this simply selects
                 every Nth sample (where N is the value passed to
                 ``decim``), i.e., it compresses the signal (see Notes).
                 If the data are not properly filtered, aliasing artifacts
                 may occur.
                 See :ref:`resampling-and-decimating` for more information.

reject_tmin, reject_tmax : float | None
    Start and end of the time window used to reject epochs based on
    peak-to-peak (PTP) amplitudes as specified via ``reject`` and ``flat``.
    The default ``None`` corresponds to the first and last time points of the
    epochs, respectively.

    .. note:: This parameter controls the time period used in conjunction with
              both, ``reject`` and ``flat``.

detrend : int | None
    If 0 or 1, the data channels (MEG and EEG) will be detrended when
    loaded. 0 is a constant (DC) detrend, 1 is a linear detrend. None
    is no detrending. Note that detrending is performed before baseline
    correction. If no DC offset is preferred (zeroth order detrending),
    either turn off baseline correction, as this may introduce a DC
    shift, or set baseline correction to use the entire time interval
    (will yield equivalent results but be slower).

on_missing : 'raise' | 'warn' | 'ignore'
    What to do if one or several event ids are not found in the recording.
    Valid keys are 'raise' | 'warn' | 'ignore'
    Default is ``'raise'``. If ``'warn'``, it will proceed but
    warn; if ``'ignore'``, it will proceed silently.

    .. note::
       If none of the event ids are found in the data, an error will be
       automatically generated irrespective of this parameter.

reject_by_annotation : bool
    Whether to reject based on annotations. If ``True`` (default), epochs
    overlapping with segments whose description begins with ``'bad'`` are
    rejected. If ``False``, no rejection based on annotations is performed.

metadata : instance of pandas.DataFrame | None
    A :class:`pandas.DataFrame` specifying metadata about each epoch.
    If not ``None``, ``len(metadata)`` must equal ``len(events)``. For
    save/load compatibility, the :class:`~pandas.DataFrame` may only contain
    :class:`str`, :class:`int`, :class:`float`, and :class:`bool` values.
    If not ``None``, then pandas-style queries may be used to select
    subsets of data, see :meth:`mne.Epochs.__getitem__`. When the Epochs object
    is subsetted, the metadata is subsetted accordingly, and the row indices
    will be modified to match ``Epochs.selection``.

    .. versionadded:: 0.16

event_repeated : str
    How to handle duplicates in ``events[:, 0]``. Can be ``'error'``
    (default), to raise an error, 'drop' to only retain the row occurring
    first in the :term:`events`, or ``'merge'`` to combine the coinciding
    events (=duplicates) into a new event (see Notes for details).

    .. versionadded:: 0.19

on_outside : 'warn' | 'raise' | 'ignore'
    What to do if an event falls outside the range of the data, such that the
    corresponding epoch cannot be created. Can be ``'warn'`` (default) to emit a
    warning, ``'raise'`` to raise an error, or ``'ignore'`` to do nothing.

    .. versionadded:: 1.13

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Attributes
----------

info : mne.Info
    The :class:`mne.Info` object with information about the sensors and methods of measurement.

event_id : dict
    Mapping from condition descriptions (strings) to integer event codes.
ch_names : list of string
    List of channel names.

selection : ndarray
    Array of indices of *selected* epochs (i.e., epochs that were not rejected, dropped,
    or ignored).
preload : bool
    Indicates whether epochs are in memory.
drop_log : tuple of tuple
    A tuple of the same length as the event array used to initialize the
    Epochs object. If the i-th original event is still part of the
    selection, drop_log[i] will be an empty tuple; otherwise it will be
    a tuple of the reasons the event is not longer in the selection, e.g.:

    - 'IGNORED'
        If it isn't part of the current subset defined by the user
    - 'NO_DATA' or 'TOO_SHORT'
        If epoch didn't contain enough data names of channels that exceeded
        the amplitude threshold
    - 'EQUALIZED_COUNTS'
        See :meth:`~mne.Epochs.equalize_event_counts`
    - 'USER'
        For user-defined reasons (see :meth:`~mne.Epochs.drop`).

    When dropping based on flat or reject parameters the tuple of
    reasons contains a tuple of channels that satisfied the rejection
    criteria.
filename : str
    The filename of the object.
times :  ndarray
    Time vector in seconds. Goes from ``tmin`` to ``tmax``. Time interval
    between consecutive time samples is equal to the inverse of the
    sampling frequency.

See Also
--------
mne.epochs.combine_event_ids
mne.Epochs.equalize_event_counts

Notes
-----
When accessing data, Epochs are detrended, baseline-corrected, and
decimated, then projectors are (optionally) applied.

For indexing and slicing using ``epochs[...]``, see
:meth:`mne.Epochs.__getitem__`.

All methods for iteration over objects (using :meth:`mne.Epochs.__iter__`,
:meth:`mne.Epochs.iter_evoked` or :meth:`mne.Epochs.next`) use the same
internal state.

If ``event_repeated`` is set to ``'merge'``, the coinciding events
(duplicates) will be merged into a single event_id and assigned a new
id_number as::

    event_id['{event_id_1}/{event_id_2}/...'] = new_id_number

For example with the event_id ``{'aud': 1, 'vis': 2}`` and the events
``[[0, 0, 1], [0, 0, 2]]``, the "merge" behavior will update both event_id
and events to be: ``{'aud/vis': 3}`` and ``[[0, 0, 3]]`` respectively.

There is limited support for :class:`~mne.Annotations` in the
:class:`~mne.Epochs` class. Currently annotations that are present in the
:class:`~mne.io.Raw` object will be preserved in the resulting
:class:`~mne.Epochs` object, but:

1. It is not yet possible to add annotations
   to the Epochs object programmatically (via code) or interactively
   (through the plot window)
2. Concatenating :class:`~mne.Epochs` objects
   that contain annotations is not supported, and any annotations will
   be dropped when concatenating.
3. Annotations will be lost on save.


## mne.Epochs.get_data(self, picks: str | numpy.ndarray | slice | None = None, item: slice | numpy.ndarray | str | list | None = None, units: str | dict | None = None, tmin: int | float | None = None, tmax: int | float | None = None, *, exclude: Union[list[str], Literal['bads'], tuple] = (), copy: bool = True, verbose: bool | str | int | None = None) -> numpy.ndarray

Get all epochs as a 3D array.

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
item : slice | array-like | str | list | None
    The items to get. See :meth:`mne.Epochs.__getitem__` for
    a description of valid options. This can be substantially faster
    for obtaining an ndarray than :meth:`~mne.Epochs.__getitem__`
    for repeated access on large Epochs objects.
    None (default) is an alias for ``slice(None)``.

    .. versionadded:: 0.20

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

    .. versionadded:: 0.24
tmin : int | float | None
    Start time of data to get in seconds.

    .. versionadded:: 0.24.0
tmax : int | float | None
    End time of data to get in seconds.

    .. versionadded:: 0.24.0
exclude : list[str] | Literal["bads"]
    Channels to exclude. If ``'bads'``, channels in ``info['bads']`` are
    excluded; pass an empty list or tuple (the default) to include all
    channels. Note: ``exclude`` is currently only applied when ``picks``
    is ``None``; it is ignored when ``picks!=None`` (to be fixed in a
    future release).

    .. versionadded:: 1.13
copy : bool
    Whether to return a copy of the object's data, or (if possible) a view.
    See :ref:`the NumPy docs <numpy:basics.copies-and-views>` for an
    explanation. Default is ``False`` in 1.6 but will change to ``True`` in 1.7,
    set it explicitly to avoid a warning in some cases. A view is only possible
    when ``item is None``, ``picks is None``, ``units is None``, and data are
    preloaded.

    .. warning::
       Using ``copy=False`` and then modifying the returned ``data`` will in
       turn modify the Epochs object. Use with caution!

    .. versionchanged:: 1.7
       The default changed from ``False`` to ``True``.

    .. versionadded:: 1.6

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
data : array of shape (n_epochs, n_channels, n_times)
    The epochs data. Will be a copy when ``copy=True`` and will be a view
    when possible when ``copy=False``.
