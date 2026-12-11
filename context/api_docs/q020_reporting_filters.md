<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.io.Raw.filter(self, l_freq: float | None, h_freq: float | None, picks: str | numpy.ndarray | slice | None = None, filter_length: str | int = 'auto', l_trans_bandwidth: float | str = 'auto', h_trans_bandwidth: float | str = 'auto', n_jobs: int | str | None = None, method: str = 'fir', iir_params: dict | None = None, phase: str = 'zero', fir_window: str = 'hamming', fir_design: str = 'firwin', skip_by_annotation: str | list[str] | tuple[str, ...] = ('edge', 'bad_acq_skip'), pad: str = 'reflect_limited', verbose: bool | str | int | None = None) -> Self

Filter a subset of channels/vertices.

Parameters
----------

l_freq : float | None
    For FIR filters, the lower pass-band edge; for IIR filters, the lower
    cutoff frequency. If None the data are only low-passed.

h_freq : float | None
    For FIR filters, the upper pass-band edge; for IIR filters, the upper
    cutoff frequency. If None the data are only high-passed.
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick all data channels. Note 
    that channels in ``info['bads']`` *will be included* if their names or 
    indices are explicitly provided.

filter_length : str | int
    Length of the FIR filter to use (if applicable):

    * **'auto' (default)**: The filter length is chosen based
      on the size of the transition regions (6.6 times the reciprocal
      of the shortest transition band for fir_window='hamming'
      and fir_design="firwin2", and half that for "firwin").
    * **str**: A human-readable time in
      units of "s" or "ms" (e.g., "10s" or "5500ms") will be
      converted to that number of samples if ``phase="zero"``, or
      the shortest power-of-two length at least that duration for
      ``phase="zero-double"``.
    * **int**: Specified length in samples. For fir_design="firwin",
      this should not be used.

l_trans_bandwidth : float | str
    Width of the transition band at the low cut-off frequency in Hz
    (high pass or cutoff 1 in bandpass). Can be "auto"
    (default) to use a multiple of ``l_freq``::

        min(max(l_freq * 0.25, 2), l_freq)

    Only used for ``method='fir'``.

h_trans_bandwidth : float | str
    Width of the transition band at the high cut-off frequency in Hz
    (low pass or cutoff 2 in bandpass). Can be "auto"
    (default in 0.14) to use a multiple of ``h_freq``::

        min(max(h_freq * 0.25, 2.), info['sfreq'] / 2. - h_freq)

    Only used for ``method='fir'``.

n_jobs : int | str
    Number of jobs to run in parallel. Can be ``'cuda'`` if ``cupy``
    is installed properly and ``method='fir'``.

method : str
    ``'fir'`` will use overlap-add FIR filtering, ``'iir'`` will use IIR
    forward-backward filtering (via :func:`~scipy.signal.filtfilt`).

iir_params : dict | None
    Dictionary of parameters to use for IIR filtering.
    If ``iir_params=None`` and ``method="iir"``, 4th order Butterworth will be used.
    For more information, see :func:`mne.filter.construct_iir_filter`.

phase : str
    Phase of the filter.
    When ``method='fir'``, symmetric linear-phase FIR filters are constructed
    with the following behaviors when ``method="fir"``:

    ``"zero"`` (default)
        The delay of this filter is compensated for, making it non-causal.
    ``"minimum"``
        A minimum-phase filter will be constructed by decomposing the zero-phase filter
        into a minimum-phase and all-pass systems, and then retaining only the
        minimum-phase system (of the same length as the original zero-phase filter)
        via :func:`scipy.signal.minimum_phase`.
    ``"zero-double"``
        *This is a legacy option for compatibility with MNE <= 0.13.*
        The filter is applied twice, once forward, and once backward
        (also making it non-causal).
    ``"minimum-half"``
        *This is a legacy option for compatibility with MNE <= 1.6.*
        A minimum-phase filter will be reconstructed from the zero-phase filter with
        half the length of the original filter.

    When ``method='iir'``, ``phase='zero'`` (default) or equivalently ``'zero-double'``
    constructs and applies IIR filter twice, once forward, and once backward (making it
    non-causal) using :func:`~scipy.signal.filtfilt`; ``phase='forward'`` will apply
    the filter once in the forward (causal) direction using
    :func:`~scipy.signal.lfilter`.

    .. versionadded:: 0.13
    .. versionchanged:: 1.7

       The behavior for ``phase="minimum"`` was fixed to use a filter of the requested
       length and improved suppression.

fir_window : str
    The window to use in FIR design, can be "hamming" (default),
    "hann" (default in 0.13), or "blackman".

    .. versionadded:: 0.15

fir_design : str
    Can be "firwin" (default) to use :func:`scipy.signal.firwin`,
    or "firwin2" to use :func:`scipy.signal.firwin2`. "firwin" uses
    a time-domain design technique that generally gives improved
    attenuation using fewer samples than "firwin2".

    .. versionadded:: 0.15

skip_by_annotation : str | list of str
    If a string (or list of str), any annotation segment that begins
    with the given string will not be included in filtering, and
    segments on either side of the given excluded annotated segment
    will be filtered separately (i.e., as independent signals).
    The default (``('edge', 'bad_acq_skip')`` will separately filter
    any segments that were concatenated by :func:`mne.concatenate_raws`
    or :meth:`mne.io.Raw.append`, or separated during acquisition.
    To disable, provide an empty list. Only used if ``inst`` is raw.

    .. versionadded:: 0.16.

pad : str
    The type of padding to use. Supports 
    all :func:`numpy.pad` ``mode`` options. Can also be ``"reflect_limited"``, which
    pads with a reflected version of each vector mirrored on the first and last values
    of the vector, followed by zeros.
    Only used for ``method='fir'``.

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
inst : same type as the input data
    The filtered data.

See Also
--------
mne.filter.create_filter
mne.Evoked.savgol_filter
mne.io.Raw.notch_filter
mne.io.Raw.resample
mne.filter.create_filter
mne.filter.filter_data
mne.filter.construct_iir_filter

Notes
-----
Applies a zero-phase low-pass, high-pass, band-pass, or band-stop
filter to the channels selected by ``picks``.
The data are modified inplace.

The object has to have the data loaded e.g. with ``preload=True``
or ``self.load_data()``.

``l_freq`` and ``h_freq`` are the frequencies below which and above
which, respectively, to filter out of the data. Thus the uses are:

    * ``l_freq < h_freq``: band-pass filter
    * ``l_freq > h_freq``: band-stop filter
    * ``l_freq is not None and h_freq is None``: high-pass filter
    * ``l_freq is None and h_freq is not None``: low-pass filter

``self.info['lowpass']`` and ``self.info['highpass']`` are only
updated with picks=None.

.. note:: If n_jobs > 1, more memory is required as
          ``len(picks) * n_times`` additional time points need to
          be temporarily stored in memory.

When working on SourceEstimates the sample rate of the original
data is inferred from tstep.

For more information, see the tutorials
:ref:`disc-filtering` and :ref:`tut-filter-resample` and
:func:`mne.filter.create_filter`.

.. versionadded:: 0.15


## mne.io.Raw.plot(self, events: numpy.ndarray | None = None, duration: float = 10.0, start: float = 0.0, n_channels: int = 20, bgcolor: str | tuple = 'w', color: dict | str | tuple | None = None, bad_color: str | tuple = 'lightgray', event_color: str | tuple | dict | None = 'cyan', *, annotation_colors: dict | None = None, annotation_regex: str = '.*', scalings: Union[Literal['auto'], dict, NoneType] = None, remove_dc: bool = True, order: numpy.ndarray | None = None, show_options: bool = False, title: str | None = None, show: bool = True, block: bool = False, highpass: float | None = None, lowpass: float | None = None, filtorder: int = 4, clipping: str | float | None = 3, show_first_samp: bool = False, proj: bool = True, group_by: str = 'type', butterfly: bool = False, decim: Union[int, Literal['auto']] = 'auto', noise_cov: 'Covariance | str | None' = None, event_id: dict | None = None, show_scrollbars: bool = True, show_scalebars: bool = True, show_zero_line: bool = False, time_format: Literal['float', 'clock'] = 'float', precompute: bool | str | None = None, use_opengl: bool | None = None, picks: str | numpy.ndarray | slice | None = None, theme: str | pathlib.Path | None = None, overview_mode: str | None = None, splash: bool = True, verbose: bool | str | int | None = None, figure_class: type | None = None) -> 'Figure | MNEQtBrowser'

Plot raw data.

Parameters
----------
events : array | None
    Events to show with vertical bars.
duration : float
    Time window (s) to plot. The lesser of this value and the duration
    of the raw file will be used.
start : float
    Initial time to show (can be changed dynamically once plotted). If
    show_first_samp is True, then it is taken relative to
    ``raw.first_samp``.
n_channels : int
    Number of channels to plot at once. Defaults to 20. The lesser of
    ``n_channels`` and ``len(raw.ch_names)`` will be shown.
    Has no effect if ``order`` is 'position', 'selection' or 'butterfly'.
bgcolor : color object
    Color of the background.
color : dict | color object | None
    Color for the data traces. If None, defaults to::

        dict(mag='darkblue', grad='b', eeg='k', eog='k', ecg='m',
             emg='k', ref_meg='steelblue', misc='k', stim='k',
             resp='k', chpi='k')

    If a dict, keys can be channel *types* (e.g., ``'eeg'``) and/or
    channel *names* (e.g., ``'SFG, Left'``); name-based entries
    take precedence over type-based ones.

bad_color : color object
    Color to make bad channels.

event_color : color object | dict | None
    Color(s) to use for :term:`events`. To show all :term:`events` in the same
    color, pass any matplotlib-compatible color. To color events differently,
    pass a `dict` that maps event names or integer event numbers to colors
    (must include entries for *all* events, or include a "fallback" entry with
    key ``-1``). If ``None``, colors are chosen from the current Matplotlib
    color cycle.
    Defaults to ``'cyan'``.
annotation_colors : dict | None
    A dictionary mapping annotation description strings to colors. Use this to
    override the default color assigned to specific annotation types (e.g.,
    ``dict(bad_segment='orange')``). Colors can be any valid Matplotlib color
    specification. Keys that do not match any annotation description in the data
    will trigger a warning. If ``None`` (default), automatic colors are used.

    .. versionadded:: 1.12.1
annotation_regex : str
    A regex pattern applied to each annotation's label.
    Matching labels remain visible, non-matching labels are hidden.

    .. versionadded:: 1.11

scalings : 'auto' | dict | None
    Scaling factors for the traces. If a dictionary where any
    value is ``'auto'``, the scaling factor is set to match the 99.5th
    percentile of the respective data. If ``'auto'``, all scalings (for all
    channel types) are set to ``'auto'``. If any values are ``'auto'`` and the
    data is not preloaded, a subset up to 100 MB will be loaded. If ``None``,
    defaults to::

        dict(mag=1e-12, grad=4e-11, eeg=20e-6, eog=150e-6, ecg=5e-4,
             emg=1e-3, ref_meg=1e-12, misc=1e-3, stim=1,
             resp=1, chpi=1e-4, whitened=1e2)

    .. note::
        A particular scaling value ``s`` corresponds to half of the visualized
        signal range around zero (i.e. from ``0`` to ``+s`` or from ``0`` to
        ``-s``). For example, the default scaling of ``20e-6`` (20µV) for EEG
        signals means that the visualized range will be 40 µV (20 µV in the
        positive direction and 20 µV in the negative direction).
remove_dc : bool
    If True remove DC component when plotting data.
order : array of int | None
    Order in which to plot data. If the array is shorter than the number of
    channels, only the given channels are plotted. If None (default), all
    channels are plotted. If ``group_by`` is ``'position'`` or
    ``'selection'``, the ``order`` parameter is used only for selecting the
    channels to be plotted.
show_options : bool
    If True, a dialog for options related to projection is shown.
title : str | None
    The title of the window. If None, the filename of the raw object is
    used; for in-memory instances without a filename (e.g.,
    `~mne.io.RawArray`), the class name and approximate size are used.
show : bool
    Show figure if True.
block : bool
    Whether to halt program execution until the figure is closed.
    Useful for setting bad channels on the fly by clicking on a line.
    May not work on all systems / platforms.
    (Only Qt) If you run from a script, this needs to
    be ``True`` or a Qt-eventloop needs to be started somewhere
    else in the script (e.g. if you want to implement the browser
    inside another Qt-Application).
highpass : float | None
    Highpass to apply when displaying data.
lowpass : float | None
    Lowpass to apply when displaying data.
    If highpass > lowpass, a bandstop rather than bandpass filter
    will be applied.
filtorder : int
    Filtering order. 0 will use FIR filtering with MNE defaults.
    Other values will construct an IIR filter of the given order
    and apply it with :func:`~scipy.signal.filtfilt` (making the effective
    order twice ``filtorder``). Filtering may produce some edge artifacts
    (at the left and right edges) of the signals during display.

    .. versionchanged:: 0.18
       Support for ``filtorder=0`` to use FIR filtering.
clipping : str | float | None
    If None, channels are allowed to exceed their designated bounds in
    the plot. If "clamp", then values are clamped to the appropriate
    range for display, creating step-like artifacts. If "transparent",
    then excessive values are not shown, creating gaps in the traces.
    If float, clipping occurs for values beyond the ``clipping`` multiple
    of their dedicated range, so ``clipping=1.`` is an alias for
    ``clipping='transparent'``.

    .. versionchanged:: 0.21
       Support for float, and default changed from None to 1.5.
show_first_samp : bool
    If True, show time axis relative to the ``raw.first_samp``.
proj : bool
    Whether to apply projectors prior to plotting (default is ``True``).
    Individual projectors can be enabled/disabled interactively (see
    Notes). This argument only affects the plot; use ``raw.apply_proj()``
    to modify the data stored in the Raw object.

group_by : str
    How to group channels. ``'type'`` groups by channel type,
    ``'original'`` plots in the order of ch_names, ``'selection'`` uses
    Elekta's channel groupings (only works for Neuromag data),
    ``'position'`` groups the channels by the positions of the sensors.
    ``'selection'`` and ``'position'`` modes allow custom selections by
    using a lasso selector on the topomap. In butterfly mode, ``'type'``
    and ``'original'`` group the channels by type, whereas ``'selection'``
    and ``'position'`` use regional grouping. ``'type'`` and ``'original'``
    modes are ignored when ``order`` is not ``None``. Defaults to ``'type'``.
butterfly : bool
    Whether to start in butterfly mode. Defaults to False.
decim : int | 'auto'
    Amount to decimate the data during display for speed purposes.
    You should only decimate if the data are sufficiently low-passed,
    otherwise aliasing can occur. The 'auto' mode (default) uses
    the decimation that results in a sampling rate least three times
    larger than ``min(info['lowpass'], lowpass)`` (e.g., a 40 Hz lowpass
    will result in at least a 120 Hz displayed sample rate).
noise_cov : instance of Covariance | str | None
    Noise covariance used to whiten the data while plotting.
    Whitened data channels are scaled by ``scalings['whitened']``,
    and their channel names are shown in italic.
    Can be a string to load a covariance from disk.
    See also :meth:`mne.Evoked.plot_white` for additional inspection
    of noise covariance properties when whitening evoked data.
    For data processed with SSS, the effective dependence between
    magnetometers and gradiometers may introduce differences in scaling,
    consider using :meth:`mne.Evoked.plot_white`.

    .. versionadded:: 0.16.0
event_id : dict | None
    Event IDs used to show at event markers (default None shows
    the event numbers).

    .. versionadded:: 0.16.0

show_scrollbars : bool
    Whether to show scrollbars when the plot is initialized. Can be toggled
    after initialization by pressing :kbd:`z` ("zen mode") while the plot
    window is focused. Default is ``True``.

    .. versionadded:: 0.19.0

show_scalebars : bool
    Whether to show scale bars when the plot is initialized. Can be toggled
    after initialization by pressing :kbd:`s` while the plot window is focused.
    Default is ``True``.

    .. versionadded:: 0.20.0

show_zero_line : bool
    Whether to show the zero line for each channel trace when the plot is
    initialized. The line always marks the true zero of the channel, even
    if the currently-visible window's mean has been subtracted for display
    (see ``remove_dc``). Can be toggled after initialization by pressing
    :kbd:`0` while the plot window is focused. Default is ``False``.

    .. versionadded:: 1.13

time_format : 'float' | 'clock'
    Style of time labels on the horizontal axis. If ``'float'``, labels will be
    number of seconds from the start of the recording. If ``'clock'``,
    labels will show "clock time" (hours/minutes/seconds) inferred from
    ``raw.info['meas_date']``. Default is ``'float'``.

    .. versionadded:: 0.24

precompute : bool | str
    Whether to load all data (not just the visible portion) into RAM and
    apply preprocessing (e.g., projectors) to the full data array in a separate
    processor thread, instead of window-by-window during scrolling. The default
    None uses the ``MNE_BROWSER_PRECOMPUTE`` variable, which defaults to
    ``'auto'``. ``'auto'`` compares available RAM space to the expected size of
    the precomputed data, and precomputes only if enough RAM is available.
    This is only used with the Qt backend.

    .. versionadded:: 0.24
    .. versionchanged:: 1.0
       Support for the ``MNE_BROWSER_PRECOMPUTE`` config variable.

use_opengl : bool | None
    Whether to use OpenGL when rendering the plot (requires ``pyopengl``).
    May increase performance, but effect is dependent on system CPU and
    graphics hardware. Only works if using the Qt backend. Default is
    None, which will use False unless the user configuration variable
    ``MNE_BROWSER_USE_OPENGL`` is set to ``'true'``,
    see :func:`mne.set_config`.

    .. versionadded:: 0.24
picks : str | array-like | slice | None
    Channels to include. Slices and lists of integers will be interpreted as 
    channel indices. In lists, channel *type* strings (e.g., ``['meg', 
    'eeg']``) will pick channels of those types, channel *name* strings (e.g., 
    ``['MEG0111', 'MEG2623']`` will pick the given channels. Can also be the 
    string values ``'all'`` to pick all channels, or ``'data'`` to pick 
    :term:`data channels`. None (default) will pick all channels. Bad channels 
    are included by default. Note that channels in ``info['bads']`` *will be 
    included* if their names or indices are explicitly provided.

theme : str | path-like
    Can be "auto", "light", or "dark" or a path-like to a
    custom stylesheet. For Dark-Mode and automatic Dark-Mode-Detection,
    `qdarkstyle <https://github.com/ColinDuquesnoy/QDarkStyleSheet>`__ and
    `darkdetect <https://github.com/albertosottile/darkdetect>`__,
    respectively, are required.    If None (default), the config option MNE_BROWSER_THEME will be used,
    defaulting to "auto" if it's not found.
    For the ``"matplotlib"`` backend, only ``"light"``, ``"dark"``,
    and ``"auto"`` are supported. For the ``"qt"`` backend, a path-like to a custom
    stylesheet is also accepted.

    .. versionadded:: 1.0

overview_mode : str | None
    Can be "channels", "empty", or "hidden" to set the overview bar mode
    for the ``'qt'`` backend. If None (default), the config option
    ``MNE_BROWSER_OVERVIEW_MODE`` will be used, defaulting to "channels"
    if it's not found.

    .. versionadded:: 1.1

splash : bool
    If True (default), a splash screen is shown during the application startup. Only
    applicable to the ``qt`` backend.

    .. versionadded:: 1.6

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

figure_class : class
    The backend specific ``MNEBrowseFigure`` class to use. This is typically used
    to pass a subclass in order to customize the plot. This parameter requires
    cooperation from the backend, and is currently only supported by the
    ``matplotlib`` backend.

    .. versionadded:: 1.13

Returns
-------

fig : matplotlib.figure.Figure | mne_qt_browser.figure.MNEQtBrowser
    Browser instance.

Notes
-----
The arrow keys (up/down/left/right) can typically be used to navigate
between channels and time ranges, but this depends on the backend
matplotlib is configured to use (e.g., mpl.use('TkAgg') should work). The
left/right arrows will scroll by 25% of ``duration``, whereas
shift+left/shift+right will scroll by 100% of ``duration``. The scaling
can be adjusted with - and + (or =) keys. The viewport dimensions can be
adjusted with page up/page down and home/end keys. Full screen mode can be
toggled with the F11 key, and scrollbars can be hidden/shown by pressing
'z'. Right-click a channel label to view its location. To mark or un-mark a
channel as bad, click on a channel label or a channel trace. The changes
will be reflected immediately in the raw object's ``raw.info['bads']``
entry.

If projectors are present, a button labelled "Prj" in the lower right
corner of the plot window opens a secondary control window, which allows
enabling/disabling specific projectors individually. This provides a means
of interactively observing how each projector would affect the raw data if
it were applied.

Annotation mode is toggled by pressing 'a', butterfly mode by pressing
'b', and whitening mode (when ``noise_cov is not None``) by pressing 'w'.
By default, the channel means are removed when ``remove_dc`` is set to
``True``. This flag can be toggled by pressing 'd'.

MNE-Python provides two different backends for browsing plots (i.e.,
:meth:`raw.plot()<mne.io.Raw.plot>`, :meth:`epochs.plot()<mne.Epochs.plot>`,
and :meth:`ica.plot_sources()<mne.preprocessing.ICA.plot_sources>`). One is
based on :mod:`matplotlib`, and the other is based on
:doc:`PyQtGraph<pyqtgraph:index>`. You can set the backend temporarily with the
context manager :func:`mne.viz.use_browser_backend`, you can set it for the
duration of a Python session using :func:`mne.viz.set_browser_backend`, and you
can set the default for your computer via
:func:`mne.set_config('MNE_BROWSER_BACKEND', 'matplotlib')<mne.set_config>`
(or ``'qt'``).

.. note:: For the PyQtGraph backend to run in IPython with ``block=False``
          you must run the magic command ``%gui qt5`` first.
.. note:: To report issues with the PyQtGraph backend, please use the
          `issues <https://github.com/mne-tools/mne-qt-browser/issues>`_
          of ``mne-qt-browser``.
