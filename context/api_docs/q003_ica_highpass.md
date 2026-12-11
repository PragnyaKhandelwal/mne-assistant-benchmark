<!-- API reference from MNE-Python 1.13.2, built by context/build_api_docs.py -->

## mne.preprocessing.ICA(n_components=None, *, noise_cov=None, rng=None, random_state=None, method='fastica', fit_params=None, max_iter='auto', allow_ref_meg=False, verbose=None)

Data decomposition using Independent Component Analysis (ICA).

This object estimates independent components from :class:`mne.io.Raw`,
:class:`mne.Epochs`, or :class:`mne.Evoked` objects. Components can
optionally be removed (for artifact repair) prior to signal reconstruction.

.. warning:: ICA is sensitive to low-frequency drifts and therefore
             requires the data to be high-pass filtered prior to fitting.
             Typically, a cutoff frequency of 1 Hz is recommended.

Parameters
----------
n_components : int | float | None
    Number of principal components (from the pre-whitening PCA step) that
    are passed to the ICA algorithm during fitting:

    - :class:`int`
        Must be greater than 1 and less than or equal to the number of
        channels.
    - :class:`float` between 0 and 1 (exclusive)
        Will select the smallest number of components required to explain
        the cumulative variance of the data greater than ``n_components``.
        Consider this hypothetical example: we have 3 components, the first
        explaining 70%, the second 20%, and the third the remaining 10%
        of the variance. Passing 0.8 here (corresponding to 80% of
        explained variance) would yield the first two components,
        explaining 90% of the variance: only by using both components the
        requested threshold of 80% explained variance can be exceeded. The
        third component, on the other hand, would be excluded.
    - ``None``
        ``0.999999`` will be used. This is done to avoid numerical
        stability problems when whitening, particularly when working with
        rank-deficient data.

    Defaults to ``None``. The actual number used when executing the
    :meth:`ICA.fit` method will be stored in the attribute
    ``n_components_`` (note the trailing underscore).

    .. versionchanged:: 0.22
       For a :class:`python:float`, the number of components will account
       for *greater than* the given variance level instead of *less than or
       equal to* it. The default (None) will also take into account the
       rank deficiency of the data.
noise_cov : None | instance of Covariance
    Noise covariance used for pre-whitening. If None (default), channels
    are scaled to unit variance ("z-standardized") as a group by channel
    type prior to the whitening by PCA.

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

random_state : None | int | instance of ~numpy.random.RandomState
    Supported for compatibility. New code should use ``rng``. If ``None``,
    NumPy's global :class:`~numpy.random.RandomState` is used.
method : 'fastica' | 'infomax' | 'jamica' | 'picard'
    The ICA method to use in the fit method. Use the ``fit_params`` argument
    to set additional parameters. Specifically, if you want Extended
    Infomax, set ``method='infomax'`` and ``fit_params=dict(extended=True)``
    (this also works for ``method='picard'``). Defaults to ``'fastica'``.
    ``method='jamica'`` fits a single ICA model. For multi-model adaptive
    mixture ICA and other advanced functionality, use the
    `jamica package <https://snesmaeili.github.io/jamica/>`__ directly. For
    reference, see :footcite:`Hyvarinen1999,BellSejnowski1995,LeeEtAl1999,AblinEtAl2018,PalmerEtAl2011`.
fit_params : dict | None
    Additional parameters passed to the ICA estimator as specified by
    ``method``. Allowed entries are determined by the various algorithm
    implementations: see :class:`~sklearn.decomposition.FastICA`,
    :func:`~picard.picard`, :func:`~mne.preprocessing.infomax`, and the
    ``jamica.amica`` function from the ``jamica`` package.
max_iter : int | 'auto'
    Maximum number of iterations during fit. If ``'auto'``, it
    will set maximum iterations to ``1000`` for ``'fastica'``
    and to ``500`` for ``'infomax'``, ``'jamica'``, or ``'picard'``. The
    actual number of iterations it took :meth:`ICA.fit` to complete will be
    stored in the ``n_iter_`` attribute.
allow_ref_meg : bool
    Allow ICA on MEG reference channels. Defaults to False.

    .. versionadded:: 0.18

verbose : bool | str | int | None
    Control verbosity of the logging output. If ``None``, use the default
    verbosity level. See the :ref:`logging documentation <tut-logging>` and
    :func:`mne.verbose` for details. Should only be passed as a keyword
    argument.

Attributes
----------
current_fit : 'unfitted' | 'raw' | 'epochs'
    Which data type was used for the fit.
ch_names : list-like
    Channel names resulting from initial picking.
n_components_ : int
    If fit, the actual number of PCA components used for ICA decomposition.
pre_whitener_ : ndarray, shape (n_channels, 1) or (n_channels, n_channels)
    If fit, array used to pre-whiten the data prior to PCA.
pca_components_ : ndarray, shape ``(n_channels, n_channels)``
    If fit, the PCA components.
pca_mean_ : ndarray, shape (n_channels,)
    If fit, the mean vector used to center the data before doing the PCA.
pca_explained_variance_ : ndarray, shape ``(n_channels,)``
    If fit, the variance explained by each PCA component.
mixing_matrix_ : ndarray, shape ``(n_components_, n_components_)``
    If fit, the whitened mixing matrix to go back from ICA space to PCA
    space.
    It is, in combination with the ``pca_components_``, used by
    :meth:`ICA.apply` and :meth:`ICA.get_components` to re-mix/project
    a subset of the ICA components into the observed channel space.
    The former method also removes the pre-whitening (z-scaling) and the
    de-meaning.
unmixing_matrix_ : ndarray, shape ``(n_components_, n_components_)``
    If fit, the whitened matrix to go from PCA space to ICA space.
    Used, in combination with the ``pca_components_``, by the methods
    :meth:`ICA.get_sources` and :meth:`ICA.apply` to unmix the observed
    data.
exclude : array-like of int
    List or np.array of sources indices to exclude when re-mixing the data
    in the :meth:`ICA.apply` method, i.e. artifactual ICA components.
    The components identified manually and by the various automatic
    artifact detection methods should be (manually) appended
    (e.g. ``ica.exclude.extend(eog_inds)``).
    (There is also an ``exclude`` parameter in the :meth:`ICA.apply`
    method.) To scrap all marked components, set this attribute to an empty
    list.

info : mne.Info | None
    The :class:`mne.Info` object with information about the sensors and methods of measurement.
n_samples_ : int
    The number of samples used on fit.
labels_ : dict
    A dictionary of independent component indices, grouped by types of
    independent components. This attribute is set by some of the artifact
    detection functions.
n_iter_ : int
    If fit, the number of iterations required to complete ICA.

Notes
-----
.. versionchanged:: 0.23
    Version 0.23 introduced the ``max_iter='auto'`` settings for maximum
    iterations. With version 0.24 ``'auto'`` will be the new
    default, replacing the current ``max_iter=200``.

.. versionchanged:: 0.23
    Warn if `~mne.Epochs` were baseline-corrected.

.. note:: If you intend to fit ICA on `~mne.Epochs`, it is  recommended to
          high-pass filter, but **not** baseline correct the data for good
          ICA performance. A warning will be emitted otherwise.

A trailing ``_`` in an attribute name signifies that the attribute was
added to the object during fitting, consistent with standard scikit-learn
practice.

ICA :meth:`fit` in MNE proceeds in two steps:

1. :term:`Whitening <whitening>` the data by means of a pre-whitening step
   (using ``noise_cov`` if provided, or the standard deviation of each
   channel type) and then principal component analysis (PCA).
2. Passing the ``n_components`` largest-variance components to the ICA
   algorithm to obtain the unmixing matrix (and by pseudoinversion, the
   mixing matrix).

ICA :meth:`apply` then:

1. Unmixes the data with the ``unmixing_matrix_``.
2. Includes ICA components based on ``ica.include`` and ``ica.exclude``.
3. Re-mixes the data with ``mixing_matrix_``.
4. Restores any data not passed to the ICA algorithm, i.e., the PCA
   components between ``n_components`` and ``n_pca_components``.

``n_pca_components`` determines how many PCA components will be kept when
reconstructing the data when calling :meth:`apply`. This parameter can be
used for dimensionality reduction of the data, or dealing with low-rank
data (such as those with projections, or MEG data processed by SSS). It is
important to remove any numerically-zero-variance components in the data,
otherwise numerical instability causes problems when computing the mixing
matrix. Alternatively, using ``n_components`` as a float will also avoid
numerical stability problems.

The ``n_components`` parameter determines how many components out of
the ``n_channels`` PCA components the ICA algorithm will actually fit.
This is not typically used for EEG data, but for MEG data, it's common to
use ``n_components < n_channels``. For example, full-rank
306-channel MEG data might use ``n_components=40`` to find (and
later exclude) only large, dominating artifacts in the data, but still
reconstruct the data using all 306 PCA components. Setting
``n_pca_components=40``, on the other hand, would actually reduce the
rank of the reconstructed data to 40, which is typically undesirable.

If you are migrating from EEGLAB and intend to reduce dimensionality via
PCA, similarly to EEGLAB's ``runica(..., 'pca', n)`` functionality,
pass ``n_components=n`` during initialization and then
``n_pca_components=n`` during :meth:`apply`. The resulting reconstructed
data after :meth:`apply` will have rank ``n``.

.. note:: Commonly used for reasons of i) computational efficiency and
          ii) additional noise reduction, it is a matter of current debate
          whether pre-ICA dimensionality reduction could decrease the
          reliability and stability of the ICA, at least for EEG data and
          especially during preprocessing :footcite:`ArtoniEtAl2018`.
          (But see also :footcite:`Montoya-MartinezEtAl2017` for a
          possibly confounding effect of the different whitening/sphering
          methods used in this paper (ZCA vs. PCA).)
          On the other hand, for rank-deficient data such as EEG data after
          average reference or interpolation, it is recommended to reduce
          the dimensionality (by 1 for average reference and 1 for each
          interpolated channel) for optimal ICA performance (see the
          `EEGLAB wiki <eeglab_wiki_>`_).

Caveat! If supplying a noise covariance, keep track of the projections
available in the cov or in the raw object. For example, if you are
interested in EOG or ECG artifacts, EOG and ECG projections should be
temporally removed before fitting ICA, for example::

    >> projs, raw.info['projs'] = raw.info['projs'], []
    >> ica.fit(raw)
    >> raw.info['projs'] = projs

Methods currently implemented are FastICA (default), Infomax, and Picard.
Standard Infomax can be quite sensitive to differences in floating point
arithmetic. Extended Infomax seems to be more stable in this respect,
enhancing reproducibility and stability of results; use Extended Infomax
via ``method='infomax', fit_params=dict(extended=True)``. Allowed entries
in ``fit_params`` are determined by the various algorithm implementations:
see :class:`~sklearn.decomposition.FastICA`, :func:`~picard.picard`,
:func:`~mne.preprocessing.infomax`.

.. note:: Picard can be used to solve the same problems as FastICA,
          Infomax, and extended Infomax, but typically converges faster
          than either of those methods. To make use of Picard's speed while
          still obtaining the same solution as with other algorithms, you
          need to specify ``method='picard'`` and ``fit_params`` as a
          dictionary with the following combination of keys:

          - ``dict(ortho=False, extended=False)`` for Infomax
          - ``dict(ortho=False, extended=True)`` for extended Infomax
          - ``dict(ortho=True, extended=True)`` for FastICA

Reducing the tolerance (set in ``fit_params``) speeds up estimation at the
cost of consistency of the obtained results. It is difficult to directly
compare tolerance levels between Infomax and Picard, but for Picard and
FastICA a good rule of thumb is ``tol_fastica == tol_picard ** 2``.

.. _eeglab_wiki: https://eeglab.org/tutorials/06_RejectArtifacts/RunICA.html#how-to-deal-with-corrupted-ica-decompositions

References
----------
.. footbibliography::
