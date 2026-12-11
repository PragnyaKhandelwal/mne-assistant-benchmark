<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.io.read_raw_bdf(input_fname: pathlib.Path | str | typing.IO, eog: list | tuple | None = None, misc: list | tuple | None = None, stim_channel: Union[Literal['auto'], str, list, int] = 'auto', exclude: list[str] | str | tuple[str, ...] = (), infer_types: bool = False, include: list[str] | str | None = None, preload: bool | str = False, units: dict | str | None = None, encoding: str = 'utf8', exclude_after_unique: bool = False, *, verbose: bool | str | int | None = None) -> mne.io.edf.edf.RawBDF

Reader function for BDF files.

Parameters
----------
input_fname : path-like | file-like
    Path to the BDF file of BDF file itself. If a file-like object is
    provided, preload must be used.

    .. versionchanged:: 1.10
        Added support for file-like objects
eog : list or tuple
    Names of channels or list of indices that should be designated EOG
    channels. Values should correspond to the electrodes in the file.
    Default is None.
misc : list or tuple
    Names of channels or list of indices that should be designated MISC
    channels. Values should correspond to the electrodes in the file.
    Default is None.
stim_channel : ``'auto'`` | str | list of str | int | list of int
    Defaults to ``'auto'``, which means that channels named ``'status'`` or
    ``'trigger'`` (case insensitive) are set to STIM. If str (or list of
    str), all channels matching the name(s) are set to STIM. If int (or
    list of ints), channels corresponding to the indices are set to STIM.
exclude : list of str | str
    Channel names to exclude. This can help when reading data with
    different sampling rates to avoid unnecessary resampling. A str is
    interpreted as a regular expression.
infer_types : bool
    If True, try to infer channel types from channel labels. If a channel
    label starts with a known type (such as 'EEG') followed by a space and
    a name (such as 'Fp1'), the channel type will be set accordingly, and
    the channel will be renamed to the original label without the prefix.
    For unknown prefixes, the type will be 'EEG' and the name will not be
    modified. If False, do not infer types and assume all channels are of
    type 'EEG'.

    .. versionadded:: 0.24.1
include : list of str | str
    Channel names to be included. A str is interpreted as a regular
    expression. 'exclude' must be empty if include is assigned.

    .. versionadded:: 1.1

preload : bool | str
    Preload data into memory for data manipulation and faster indexing.
    If True, the data will be preloaded into memory (fast, requires
    large amount of memory). If preload is a string, it is the name of a
    freshly created memory-mapped file used to store the data on the hard
    drive (slower, requires less memory). An existing file is overwritten.
    The caller owns the file and is responsible for removing it after the
    Raw object is no longer in use. For supported Raw readers, the exact string
    ``"auto"`` instead reuses decoded data below the directory configured by
    :func:`mne.set_cache_dir`. Entries persist without a size limit and are mapped
    copy-on-write. Use ``Path("auto")`` for a literal filename.

    .. versionchanged:: 1.13
       Support for the ``"auto"`` decoded-data cache was added.

units : dict | str
    The units of the channels as stored in the file. This argument
    is useful only if the units are missing from the original file.
    If a dict, it must map a channel name to its unit, and if str
    it is assumed that all channels have the same units.

encoding : str
    Encoding of annotations channel(s). Default is "utf8" (the only correct
    encoding according to the EDF+ standard).

exclude_after_unique : bool
    If True, exclude channels are searched for after they have been made
    unique. This is useful to choose channels that have been made unique
    by adding a suffix.  If False, the original names are checked.

    .. versionchanged:: 1.7

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------
raw : instance of RawBDF
    The raw instance.
    See :class:`mne.io.Raw` for documentation of attributes and methods.

See Also
--------
mne.io.read_raw_edf : Reader function for EDF and EDF+ files.
mne.io.read_raw_gdf : Reader function for GDF files.
mne.io.Raw : Documentation of attributes and methods of RawEDF.

Notes
-----
:class:`mne.io.Raw` only stores signals with matching sampling frequencies.
Therefore, if mixed sampling frequency signals are requested, all signals
are upsampled to the highest loaded sampling frequency. In this case, using
preload=True is recommended, as otherwise, edge artifacts appear when
slices of the signal are requested.

Biosemi devices trigger codes are encoded in 16-bit format, whereas system
codes (CMS in/out-of range, battery low, etc.) are coded in bits 16-23 of
the status channel (see http://www.biosemi.com/faq/trigger_signals.htm).
To retrieve correct event values (bits 1-16), one could do:

    >>> events = mne.find_events(...)  # doctest:+SKIP
    >>> events[:, 2] &= (2**16 - 1)  # doctest:+SKIP

The above operation can be carried out directly in :func:`mne.find_events`
using the ``mask`` parameter as follows:

    >>> events = mne.find_events(..., mask=2**16 - 1)  # doctest:+SKIP

See :func:`mne.find_events` for more details.

It is also possible to retrieve system codes, but no particular effort has
been made to decode these in MNE. In case it is necessary, for instance to
check the CMS bit, the following operation can be carried out:

    >>> cms_bit = 20  # doctest:+SKIP
    >>> cms_high = (events[:, 2] & (1 << cms_bit)) != 0  # doctest:+SKIP

It is worth noting that in some special cases, it may be necessary to shift
event values in order to retrieve correct event triggers. This depends on
the triggering device used to perform the synchronization. For instance, in
some files events need to be shifted by 8 bits:

    >>> events[:, 2] >>= 8  # doctest:+SKIP

TAL channels called 'BDF Annotations' are parsed and extracted annotations
are stored in raw.annotations. Use :func:`mne.events_from_annotations` to
obtain events from these annotations.

If channels named 'status' or 'trigger' are present, they are considered as
STIM channels by default. Use :func:`mne.find_events` to parse events
encoded in such analog stim channels.


## mne.find_events(raw, stim_channel=None, output='onset', consecutive='increasing', min_duration=0, shortest_event=2, mask=None, uint_cast=False, mask_type='and', initial_event=False, verbose=None)

Find :term:`events` from raw file.

See :ref:`tut-events-vs-annotations` and :ref:`tut-event-arrays`
for more information about events.

Parameters
----------
raw : Raw object
    The raw data.
stim_channel : None | str | list of str
    Name of the stim channel or all the stim channels
    affected by triggers. If None, the config variables
    'MNE_STIM_CHANNEL', 'MNE_STIM_CHANNEL_1', 'MNE_STIM_CHANNEL_2',
    etc. are read. If these are not found, it will fall back to
    'STI 014' if present, then fall back to the first channel of type
    'stim', if present. If multiple channels are provided
    then the returned events are the union of all the events
    extracted from individual stim channels.
output : 'onset' | 'offset' | 'step'
    Whether to report when events start, when events end, or both.
consecutive : bool | 'increasing'
    If True, consider instances where the value of the events
    channel changes without first returning to zero as multiple
    events. If False, report only instances where the value of the
    events channel changes from/to zero. If 'increasing', report
    adjacent events only when the second event code is greater than
    the first.
min_duration : float
    The minimum duration of a change in the events channel required
    to consider it as an event (in seconds).
shortest_event : int
    Minimum number of samples an event must last (default is 2). If the
    duration is less than this an exception will be raised.
mask : int | None
    The value of the digital mask to apply to the stim channel values.
    If None (default), no masking is performed.
uint_cast : bool
    If True (default False), do a cast to ``uint16`` on the channel
    data. This can be used to fix a bug with STI101 and STI014 in
    Neuromag acquisition setups that use channel STI016 (channel 16
    turns data into e.g. -32768), similar to ``mne_fix_stim14 --32``
    in MNE-C.

    .. versionadded:: 0.12
mask_type : 'and' | 'not_and'
    The type of operation between the mask and the trigger.
    Choose 'and' (default) for MNE-C masking behavior.

    .. versionadded:: 0.13
initial_event : bool
    If True (default False), an event is created if the stim channel has a
    value different from 0 as its first sample. This is useful if an event
    at t=0s is present.

    .. versionadded:: 0.16

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Returns
-------

events : ndarray of int, shape (n_events, 3)
    The identity and timing of experimental events, around which the epochs were
    created. See :term:`events` for more information.

See Also
--------
find_stim_steps : Find all the steps in the stim channel.
read_events : Read events from disk.
write_events : Write events to disk.

Notes
-----
.. warning:: If you are working with downsampled data, events computed
             before decimation are no longer valid. Please recompute
             your events after decimation, but note this reduces the
             precision of event timing.

Examples
--------
Consider data with a stim channel that looks like::

    [0, 32, 32, 33, 32, 0]

By default, find_events returns all samples at which the value of the
stim channel increases::

    >>> print(find_events(raw)) # doctest: +SKIP
    [[ 1  0 32]
     [ 3 32 33]]

If consecutive is False, find_events only returns the samples at which
the stim channel changes from zero to a non-zero value::

    >>> print(find_events(raw, consecutive=False)) # doctest: +SKIP
    [[ 1  0 32]]

If consecutive is True, find_events returns samples at which the
event changes, regardless of whether it first returns to zero::

    >>> print(find_events(raw, consecutive=True)) # doctest: +SKIP
    [[ 1  0 32]
     [ 3 32 33]
     [ 4 33 32]]

If output is 'offset', find_events returns the last sample of each event
instead of the first one::

    >>> print(find_events(raw, consecutive=True, # doctest: +SKIP
    ...                   output='offset'))
    [[ 2 33 32]
     [ 3 32 33]
     [ 4  0 32]]

If output is 'step', find_events returns the samples at which an event
starts or ends::

    >>> print(find_events(raw, consecutive=True, # doctest: +SKIP
    ...                   output='step'))
    [[ 1  0 32]
     [ 3 32 33]
     [ 4 33 32]
     [ 5 32  0]]

To ignore spurious events, it is also possible to specify a minimum
event duration. Assuming our events channel has a sample rate of
1000 Hz::

    >>> print(find_events(raw, consecutive=True, # doctest: +SKIP
    ...                   min_duration=0.002))
    [[ 1  0 32]]

For the digital mask, if mask_type is set to 'and' it will take the
binary representation of the digital mask, e.g. 5 -> '00000101', and will
allow the values to pass where mask is one, e.g.::

          7 '0000111' <- trigger value
         37 '0100101' <- mask
     ----------------
          5 '0000101'

For the digital mask, if mask_type is set to 'not_and' it will take the
binary representation of the digital mask, e.g. 5 -> '00000101', and will
block the values where mask is one, e.g.::

          7 '0000111' <- trigger value
         37 '0100101' <- mask
     ----------------
          2 '0000010'
