<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.EpochsArray(data: numpy.ndarray, info: mne._fiff.meas_info.Info, events: numpy.ndarray | None = None, tmin: float = 0.0, event_id: int | list[int] | dict | str | list[str] | None = None, reject: dict | None = None, flat: dict | None = None, reject_tmin: float | None = None, reject_tmax: float | None = None, baseline: tuple[float | None, float | None] | None = None, proj: Union[bool, Literal['delayed']] = True, on_missing: Literal['raise', 'warn', 'ignore'] = 'raise', metadata: 'DataFrame | None' = None, selection: collections.abc.Iterable | None = None, *, on_outside: Literal['warn', 'raise', 'ignore'] = 'warn', drop_log: tuple | None = None, raw_sfreq: float | None = None, verbose: bool | str | int | None = None)

Epochs object from numpy array.

Parameters
----------
data : array, shape (n_epochs, n_channels, n_times)
    The channels' time series for each epoch. See notes for proper units of
    measure.

info : mne.Info
    The :class:`mne.Info` object with information about the sensors and methods of measurement. Consider using :func:`mne.create_info` to populate this
    structure.

events : ndarray of int, shape (n_events, 3)
    The identity and timing of experimental events, around which the epochs were
    created. See :term:`events` for more information.Events that don't match
    the events of interest as specified by ``event_id`` will be marked as
    ``IGNORED`` in the drop log.

tmin : float
    Start time before event. If nothing provided, defaults to 0.

event_id : int | list of int | dict | str | list of str | None
    The id of the :term:`events` to consider. If dict, the keys can later be
    used to access associated :term:`events`. Example:
    dict(auditory=1, visual=3). If int, a dict will be created with the id as
    string. If a list of int, all :term:`events` with the IDs specified in the list
    are used. If a str or list of str, ``events`` must be ``None`` to use annotations
    and then the IDs must be the name(s) of the annotations to use.
    If None, all :term:`events` will be used and a dict is created
    with string integer names corresponding to the event id integers.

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

reject_tmin, reject_tmax : float | None
    Start and end of the time window used to reject epochs based on
    peak-to-peak (PTP) amplitudes as specified via ``reject`` and ``flat``.
    The default ``None`` corresponds to the first and last time points of the
    epochs, respectively.

    .. note:: This parameter controls the time period used in conjunction with
              both, ``reject`` and ``flat``.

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

    Defaults to ``None``, i.e. no baseline correction.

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

on_missing : 'raise' | 'warn' | 'ignore'
    What to do if one or several event ids are not found in the recording.
    Valid keys are 'raise' | 'warn' | 'ignore'
    Default is ``'raise'``. If ``'warn'``, it will proceed but
    warn; if ``'ignore'``, it will proceed silently.

    .. note::
       If none of the event ids are found in the data, an error will be
       automatically generated irrespective of this parameter.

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

selection : iterable | None
    Iterable of indices of selected epochs. If ``None``, will be
    automatically generated, corresponding to all non-zero events.

on_outside : 'warn' | 'raise' | 'ignore'
    What to do if an event falls outside the range of the data, such that the
    corresponding epoch cannot be created. Can be ``'warn'`` (default) to emit a
    warning, ``'raise'`` to raise an error, or ``'ignore'`` to do nothing.

    .. versionadded:: 1.13

drop_log : tuple | None
    Tuple of tuple of strings indicating which epochs have been marked to
    be ignored.

    .. versionadded:: 1.3

raw_sfreq : float
    The original Raw object sampling rate. If None, then it is set to
    ``info['sfreq']``.

    .. versionadded:: 1.3

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

See Also
--------
create_info
EvokedArray
io.RawArray

Notes
-----
Proper units of measure:

* V: eeg, eog, seeg, dbs, emg, ecg, bio, ecog
* T: mag
* T/m: grad
* M: hbo, hbr
* Am: dipole
* AU: misc

EpochsArray does not set `Annotations`. If you would like to create
simulated data with Annotations that are then preserved in the Epochs
object, you would use `mne.io.RawArray` first and then create an
`mne.Epochs` object.
