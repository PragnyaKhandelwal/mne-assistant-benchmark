<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.io.Raw.compute_psd(self, method: Literal['welch', 'multitaper'] = 'welch', fmin: float = 0, fmax: float = inf, tmin: float | None = None, tmax: float | None = None, picks: str | numpy.ndarray | slice | None = None, exclude: Union[list[str], tuple[str, ...], Literal['bads']] = (), proj: bool = False, remove_dc: bool = True, reject_by_annotation: bool = True, *, n_jobs: int | None = 1, verbose: bool | str | int | None = None, **method_kw) -> mne.time_frequency.spectrum.Spectrum

Perform spectral analysis on sensor data.

Parameters
----------

method : ``'welch'`` | ``'multitaper'``
    Spectral estimation method. ``'welch'`` uses Welch's
    method :footcite:p:`Welch1967`, ``'multitaper'`` uses DPSS
    tapers :footcite:p:`Slepian1978`.
    Note that ``"multitaper"`` cannot be used if ``reject_by_annotation=True``
    and there are ``"bad_*"`` annotations in the :class:`~mne.io.Raw` data;
    in such cases use ``"welch"``. Default is ``'welch'``.
fmin, fmax : float
    The lower- and upper-bound on frequencies of interest. Default is
    ``fmin=0, fmax=np.inf`` (spans all frequencies present in the data).
tmin, tmax : float | None
    First and last times to include, in seconds. ``None`` uses the first or
    last time present in the data. Default is ``tmin=None, tmax=None`` (all
    times).
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick good data channels 
    (excluding reference MEG channels). Note that channels in ``info['bads']`` 
    *will be included* if their names or indices are explicitly provided.
exclude : list of str | 'bads'
    Channel names to exclude. If ``'bads'``, channels
    in ``info['bads']`` are excluded; pass an empty list to
    include all channels (including "bad" channels, if any).
proj : bool
    Whether to apply SSP projection vectors before spectral estimation.
    Default is ``False``.

remove_dc : bool
    If ``True``, the mean is subtracted from each segment before computing
    its spectrum.
reject_by_annotation : bool
    Whether to omit bad spans of data before spectral estimation. If
    ``True``, spans with annotations whose description begins with
    ``bad`` will be omitted.
n_jobs : int | None
    The number of jobs to run in parallel. If ``-1``, it is set
    to the number of CPU cores. Requires the :mod:`joblib` package.
    ``None`` (default) is a marker for 'unset' that will be interpreted
    as ``n_jobs=1`` (sequential execution) unless the call is performed under
    a :class:`joblib:joblib.parallel_config` context manager that sets another
    value for ``n_jobs``.

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.
**method_kw
    Additional keyword arguments passed to the spectral estimation
    function (e.g., ``n_fft, n_overlap, n_per_seg, average, window``
    for Welch method, or ``bandwidth, adaptive, low_bias, normalization``
    for multitaper method). See :func:`~mne.time_frequency.psd_array_welch`
    and :func:`~mne.time_frequency.psd_array_multitaper` for details. Note
    that for Welch method if ``n_fft`` is unspecified its default will be
    the smaller of ``2048`` or the number of available time samples (taking into
    account ``tmin`` and ``tmax``), not ``256`` as in
    :func:`~mne.time_frequency.psd_array_welch`.

Returns
-------
spectrum : instance of Spectrum
    The spectral representation of the data.

Notes
-----
.. versionadded:: 1.2

References
----------
.. footbibliography::


## mne.Epochs.compute_psd(self, method: Literal['welch', 'multitaper'] = 'multitaper', fmin: float = 0, fmax: float = inf, tmin: float | None = None, tmax: float | None = None, picks: str | numpy.ndarray | slice | None = None, proj: bool = False, remove_dc: bool = True, exclude: Union[list[str], tuple[str, ...], Literal['bads']] = (), *, n_jobs: int | None = 1, verbose: bool | str | int | None = None, **method_kw) -> mne.time_frequency.spectrum.EpochsSpectrum

Perform spectral analysis on sensor data.

Parameters
----------

method : ``'welch'`` | ``'multitaper'``
    Spectral estimation method. ``'welch'`` uses Welch's
    method :footcite:p:`Welch1967`, ``'multitaper'`` uses DPSS
    tapers :footcite:p:`Slepian1978`.
    Default is ``'multitaper'``.
fmin, fmax : float
    The lower- and upper-bound on frequencies of interest. Default is
    ``fmin=0, fmax=np.inf`` (spans all frequencies present in the data).
tmin, tmax : float | None
    First and last times to include, in seconds. ``None`` uses the first or
    last time present in the data. Default is ``tmin=None, tmax=None`` (all
    times).
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick good data channels 
    (excluding reference MEG channels). Note that channels in ``info['bads']`` 
    *will be included* if their names or indices are explicitly provided.
proj : bool
    Whether to apply SSP projection vectors before spectral estimation.
    Default is ``False``.

remove_dc : bool
    If ``True``, the mean is subtracted from each segment before computing
    its spectrum.
exclude : list of str | 'bads'
    Channel names to exclude. If ``'bads'``, channels
    in ``info['bads']`` are excluded; pass an empty list to
    include all channels (including "bad" channels, if any).
n_jobs : int | None
    The number of jobs to run in parallel. If ``-1``, it is set
    to the number of CPU cores. Requires the :mod:`joblib` package.
    ``None`` (default) is a marker for 'unset' that will be interpreted
    as ``n_jobs=1`` (sequential execution) unless the call is performed under
    a :class:`joblib:joblib.parallel_config` context manager that sets another
    value for ``n_jobs``.

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.
**method_kw
    Additional keyword arguments passed to the spectral estimation
    function (e.g., ``n_fft, n_overlap, n_per_seg, average, window``
    for Welch method, or ``bandwidth, adaptive, low_bias, normalization``
    for multitaper method). See :func:`~mne.time_frequency.psd_array_welch`
    and :func:`~mne.time_frequency.psd_array_multitaper` for details. Note
    that for Welch method if ``n_fft`` is unspecified its default will be
    the smaller of ``2048`` or the number of available time samples (taking into
    account ``tmin`` and ``tmax``), not ``256`` as in
    :func:`~mne.time_frequency.psd_array_welch`.

Returns
-------
spectrum : instance of EpochsSpectrum
    The spectral representation of each epoch.

Notes
-----
.. versionadded:: 1.2

References
----------
.. footbibliography::
