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


## mne.compute_raw_covariance(raw, tmin=0, tmax=None, tstep=0.2, reject=None, flat=None, picks=None, *, on_few_samples='warn', method='empirical', method_params=None, cv=3, scalings=None, n_jobs=None, return_estimators=False, reject_by_annotation=True, rank=None, verbose=None)

Estimate noise covariance matrix from a continuous segment of raw data.

It is typically useful to estimate a noise covariance from empty room
data or time intervals before starting the stimulation.

.. note:: To estimate the noise covariance from epoched data, use
          :func:`mne.compute_covariance` instead.

Parameters
----------
raw : instance of Raw
    Raw data.
tmin : float
    Beginning of time interval in seconds. Defaults to 0.
tmax : float | None
    End of time interval in seconds. If None (default), use the end of the
    recording.
tstep : float | None
    Length of data chunks for artifact rejection in seconds.
    Can also be None to use a single epoch of (tmax - tmin)
    duration. This can use a lot of memory for large ``Raw``
    instances.
reject : dict | None
    Rejection parameters based on peak-to-peak amplitude.
    Valid keys are 'grad' | 'mag' | 'eeg' | 'eog' | 'ecg'.
    If reject is None then no rejection is done. Example::

        reject = dict(grad=4000e-13, # T / m (gradiometers)
                      mag=4e-12, # T (magnetometers)
                      eeg=40e-6, # V (EEG channels)
                      eog=250e-6 # V (EOG channels)
                      )

flat : dict | None
    Rejection parameters based on flatness of signal.
    Valid keys are 'grad' | 'mag' | 'eeg' | 'eog' | 'ecg', and values
    are floats that set the minimum acceptable peak-to-peak amplitude.
    If flat is None then no rejection is done.
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick good data channels 
    (excluding reference MEG channels). Note that channels in ``info['bads']`` 
    *will be included* if their names or indices are explicitly provided.
on_few_samples : str
    Can be 'warn' (default), 'ignore', or 'raise' to control behavior when
    there are fewer samples than channels, which can lead to inaccurate
    covariance or rank estimates.

    .. versionadded:: 1.11
method : str | list | None
    The method used for covariance estimation.
    See :func:`mne.compute_covariance`.

    .. versionadded:: 0.12
method_params : dict | None
    Additional parameters to the estimation procedure.
    See :func:`mne.compute_covariance`.

    .. versionadded:: 0.12
cv : int | sklearn.model_selection object
    The cross validation method. Defaults to 3, which will
    internally trigger by default :class:`sklearn.model_selection.KFold`
    with 3 splits.

    .. versionadded:: 0.12
scalings : dict | None
    Defaults to ``dict(mag=1e15, grad=1e13, eeg=1e6)``.
    These defaults will scale magnetometers and gradiometers
    at the same unit.

    .. versionadded:: 0.12
n_jobs : int | None
    The number of jobs to run in parallel. If ``-1``, it is set
    to the number of CPU cores. Requires the :mod:`joblib` package.
    ``None`` (default) is a marker for 'unset' that will be interpreted
    as ``n_jobs=1`` (sequential execution) unless the call is performed under
    a :class:`joblib:joblib.parallel_config` context manager that sets another
    value for ``n_jobs``.

    .. versionadded:: 0.12
return_estimators : bool
    Whether to return all estimators or the best. Only considered if
    method equals 'auto' or is a list of str. Defaults to False.

    .. versionadded:: 0.12

reject_by_annotation : bool
    Whether to reject based on annotations. If ``True`` (default), epochs
    overlapping with segments whose description begins with ``'bad'`` are
    rejected. If ``False``, no rejection based on annotations is performed.

    .. versionadded:: 0.14

rank : None | 'info' | 'full' | dict
    This controls the rank computation that can be read from the
    measurement info or estimated from the data. When a noise covariance
    is used for whitening, this should reflect the rank of that covariance,
    otherwise amplification of noise components can occur in whitening (e.g.,
    often during source localization).

    :data:`python:None`
        The rank will be estimated from the data after proper scaling of
        different channel types.
    ``'info'``
        The rank is inferred from ``info``. If data have been processed
        with Maxwell filtering, the Maxwell filtering header is used.
        Otherwise, the channel counts themselves are used.
        In both cases, the number of projectors is subtracted from
        the (effective) number of channels in the data.
        For example, if Maxwell filtering reduces the rank to 68, with
        two projectors the returned value will be 66.
    ``'full'``
        The rank is assumed to be full, i.e. equal to the
        number of good channels. If a `~mne.Covariance` is passed, this can
        make sense if it has been (possibly improperly) regularized without
        taking into account the true data rank.
    :class:`dict`
        Calculate the rank only for a subset of channel types, and explicitly
        specify the rank for the remaining channel types. This can be
        extremely useful if you already **know** the rank of (part of) your
        data, for instance in case you have calculated it earlier.

        This parameter must be a dictionary whose **keys** correspond to
        channel types in the data (e.g. ``'meg'``, ``'mag'``, ``'grad'``,
        ``'eeg'``), and whose **values** are integers representing the
        respective ranks. For example, ``{'mag': 90, 'eeg': 45}`` will assume
        a rank of ``90`` and ``45`` for magnetometer data and EEG data,
        respectively.

        The ranks for all channel types present in the data, but
        **not** specified in the dictionary will be estimated empirically.
        That is, if you passed a dataset containing magnetometer, gradiometer,
        and EEG data together with the dictionary from the previous example,
        only the gradiometer rank would be determined, while the specified
        magnetometer and EEG ranks would be taken for granted.

    The default is ``None``.

    .. versionadded:: 0.17

    .. versionadded:: 0.18
       Support for 'info' mode.

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
cov : instance of Covariance | list
    The computed covariance. If method equals 'auto' or is a list of str
    and return_estimators equals True, a list of covariance estimators is
    returned (sorted by log-likelihood, from high to low, i.e. from best
    to worst).

See Also
--------
compute_covariance : Estimate noise covariance matrix from epoched data.

Notes
-----
This function will:

1. Partition the data into evenly spaced, equal-length epochs.
2. Load them into memory.
3. Subtract the mean across all time points and epochs for each channel.
4. Process the :class:`Epochs` by :func:`compute_covariance`.

This will produce a slightly different result compared to using
:func:`make_fixed_length_events`, :class:`Epochs`, and
:func:`compute_covariance` directly, since that would (with the recommended
baseline correction) subtract the mean across time *for each epoch*
(instead of across epochs) for each channel.
