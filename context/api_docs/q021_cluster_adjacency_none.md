<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.stats.spatio_temporal_cluster_1samp_test(X, threshold=None, n_permutations=1024, tail=0, stat_fun=None, adjacency=None, n_jobs=None, max_step=1, spatial_exclude=None, step_down_p=0, t_power=1, out_type='indices', check_disjoint=False, buffer_size=1000, verbose=None, *, rng=None, seed=None)

Non-parametric cluster-level paired t-test for spatio-temporal data.

This function provides a convenient wrapper for
:func:`mne.stats.permutation_cluster_1samp_test`, for use with data
organized in the form (observations × time × space),
(observations × frequencies × space), or optionally
(observations × time × frequencies × space). For details, see
:footcite:p:`MarisOostenveld2007,Sassenhagen2019`.

Parameters
----------
X : array, shape (n_observations, p[, q], n_vertices)
    The data to be clustered. The first dimension should correspond to the
    difference between paired samples (observations) in two conditions.
    The second, and optionally third, dimensions correspond to the
    time or time-frequency data. And, the last dimension should be spatial.

threshold : float | dict | None
    The so-called "cluster forming threshold" in the form of a test statistic
    (note: this is not an alpha level / "p-value").
    If numeric, vertices with data values more extreme than ``threshold`` will
    be used to form clusters. If ``None``, a t-threshold will be chosen
    automatically that corresponds to a p-value of 0.05 for the given number of
    observations (only valid when using a t-statistic). If ``threshold`` is a
    :class:`dict` (with keys ``'start'`` and ``'step'``) then threshold-free
    cluster enhancement (TFCE) will be used (see the
    :ref:`TFCE example <tfce_example>` and :footcite:`SmithNichols2009`).
    See Notes for an example on how to compute a threshold based on
    a particular p-value for one-tailed or two-tailed tests.

n_permutations : int | 'all'
    The number of permutations to compute. Can be 'all' to perform
    an exact test.

tail : int
    If tail is 1, the statistic is thresholded above threshold.
    If tail is -1, the statistic is thresholded below threshold.
    If tail is 0, the statistic is thresholded on both sides of
    the distribution.

stat_fun : callable | None
    Function called to calculate the test statistic. Must accept 1D-array as
    input and return a 1D array. If ``None`` (the default), uses
    `mne.stats.ttest_1samp_no_p`.

adjacency : scipy.sparse.spmatrix | None | False
    Defines adjacency between locations in the data, where "locations" can be
    spatial vertices, frequency bins, time points, etc. For spatial vertices
    (i.e. sensor space data), see :func:`mne.channels.find_ch_adjacency` or
    :func:`mne.spatial_inter_hemi_adjacency`. For source space data, see
    :func:`mne.spatial_src_adjacency` or
    :func:`mne.spatio_temporal_src_adjacency`. If ``False``, assumes
    no adjacency (each location is treated as independent and unconnected).
    If ``None``, a regular lattice adjacency is assumed, connecting
    each spatial location to its neighbor(s) along the last dimension
    of  ``X``.
    If ``adjacency`` is a matrix, it is assumed to be symmetric (only the
    upper triangular half is used) and must be square with dimension equal to
    ``X.shape[-1]`` (n_vertices) or ``X.shape[-1] * X.shape[-2]``
    (n_times * n_vertices) or (optionally)
    ``X.shape[-1] * X.shape[-2] * X.shape[-3]``
    (n_times * n_freqs * n_vertices). If spatial adjacency is uniform in time, it is recommended to use a square matrix with dimension ``X.shape[-1]`` (n_vertices) to save memory and computation, and to use ``max_step`` to define the extent of temporal adjacency to consider when clustering.
n_jobs : int | None
    The number of jobs to run in parallel. If ``-1``, it is set
    to the number of CPU cores. Requires the :mod:`joblib` package.
    ``None`` (default) is a marker for 'unset' that will be interpreted
    as ``n_jobs=1`` (sequential execution) unless the call is performed under
    a :class:`joblib:joblib.parallel_config` context manager that sets another
    value for ``n_jobs``.

max_step : int
    Maximum distance between samples along the second axis of ``X`` to be
    considered adjacent (typically the second axis is the "time" dimension).
    Only used when ``adjacency`` has shape (n_vertices, n_vertices), that is,
    when adjacency is only specified for sensors (e.g., via
    :func:`mne.channels.find_ch_adjacency`), and not via sensors **and**
    further dimensions such as time points (e.g., via an additional call of
    :func:`mne.stats.combine_adjacency`).
spatial_exclude : list of int or None
    List of spatial indices to exclude from clustering.

step_down_p : float
    To perform a step-down-in-jumps test, pass a p-value for clusters to
    exclude from each successive iteration. Default is zero, perform no
    step-down test (since no clusters will be smaller than this value).
    Setting this to a reasonable value, e.g. 0.05, can increase sensitivity
    but costs computation time.

t_power : float
    Power to raise the statistical values (usually t-values) by before
    summing (sign will be retained). Note that ``t_power=0`` will give a
    count of locations in each cluster, ``t_power=1`` will weight each location
    by its statistical score.

out_type : 'mask' | 'indices'
    Output format of clusters within a list.
    If ``'mask'``, returns a list of boolean arrays,
    each with the same shape as the input data (or slices if the shape is 1D
    and adjacency is None), with ``True`` values indicating locations that are
    part of a cluster. If ``'indices'``, returns a list of tuple of ndarray,
    where each ndarray contains the indices of locations that together form the
    given cluster along the given dimension. Note that for large datasets,
    ``'indices'`` may use far less memory than ``'mask'``.
    Default is ``'indices'``.

check_disjoint : bool
    Whether to check if the connectivity matrix can be separated into disjoint
    sets before clustering. This may lead to faster clustering, especially if
    the second dimension of ``X`` (usually the "time" dimension) is large.

buffer_size : int | None
    Block size to use when computing test statistics. This can significantly
    reduce memory usage when ``n_jobs > 1`` and memory sharing between
    processes is enabled (see :func:`mne.set_cache_dir`), because ``X`` will be
    shared between processes and each process only needs to allocate space for
    a small block of locations at a time.

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

rng : None | int | instance of ~numpy.random.Generator | ~numpy.random.RandomState
    The random number generator (RNG). If ``None`` (default), a new
    :class:`numpy.random.Generator` seeded from entropy is used. Pass an int or
    a :class:`numpy.random.Generator` for reproducible results, or a legacy
    :class:`~numpy.random.RandomState` to control the random-number stream or
    for interoperability with third-party code such as scikit-learn that does
    not accept generators. An integer seed uses
    :func:`numpy.random.default_rng` and therefore produces a different stream
    than the same integer passed to a legacy ``random_state`` or ``seed``
    parameter.

    .. versionadded:: 1.13

seed : None | int | instance of ~numpy.random.RandomState
    Supported for compatibility. New code should use ``rng``. If ``None``,
    NumPy's global :class:`~numpy.random.RandomState` is used.

Returns
-------
t_obs : array, shape (p[, q], n_vertices)
    T-statistic observed for all variables.
clusters : list
    List type defined by out_type above.
cluster_pv : array
    P-value for each cluster.
H0 : array, shape (n_permutations,)
    Max cluster level stats observed under permutation.

Notes
-----

For computing a ``threshold`` based on a p-value, use the conversion
from :meth:`scipy.stats.rv_continuous.ppf`::

    pval = 0.001  # arbitrary
    df = n_observations - 1  # degrees of freedom for the test
    thresh = scipy.stats.t.ppf(1 - pval / 2, df)  # two-tailed, t distribution

For a one-tailed test (``tail=1``), don't divide the p-value by 2.
For testing the lower tail (``tail=-1``), don't subtract ``pval`` from 1.

References
----------
.. footbibliography::


## mne.channels.find_ch_adjacency(info, ch_type)

Find the adjacency matrix for the given channels.

This function tries to infer the appropriate adjacency matrix template
for the given channels. If a template is not found, the adjacency matrix
is computed using Delaunay triangulation based on 2D sensor locations.

Parameters
----------

info : mne.Info
    The :class:`mne.Info` object with information about the sensors and methods of measurement.
ch_type : str | None
    The channel type for computing the adjacency matrix. Currently
    supports ``'mag'``, ``'grad'``, ``'eeg'`` and ``None``.
    If ``None``, the info must contain only one channel type.

Returns
-------
ch_adjacency : scipy.sparse.csr_array, shape (n_channels, n_channels)
    The adjacency matrix.
ch_names : list
    The list of channel names present in adjacency matrix.

See Also
--------
mne.viz.plot_ch_adjacency
mne.stats.combine_adjacency
get_builtin_ch_adjacencies
read_ch_adjacency

Notes
-----
.. versionadded:: 0.15

Automatic detection of an appropriate adjacency matrix template only
works for MEG data at the moment. This means that the adjacency matrix
is always computed for EEG data and never loaded from a template file. If
you want to load a template for a given montage use
:func:`read_ch_adjacency` directly.

.. warning::
    If Delaunay triangulation is used to calculate the adjacency matrix it
    may yield partially unexpected results (e.g., include unwanted edges
    between non-adjacent sensors). Therefore, it is recommended to check
    (and, if necessary, manually modify) the result by inspecting it
    via :func:`mne.viz.plot_ch_adjacency`.

Note that depending on your use case, you may need to additionally use
:func:`mne.stats.combine_adjacency` to prepare a final "adjacency"
to pass to the eventual function.
