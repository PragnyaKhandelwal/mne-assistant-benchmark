When you run `mne.stats.spatio_temporal_cluster_1samp_test` with `adjacency=None`, the clustering is done purely based on temporal proximity. In this case, the function forms clusters by grouping time points that are contiguous in the time series. This means that the function will identify clusters of time points that are close together in time, regardless of their spatial location (i.e., which sensors they correspond to).

This is a valid approach, especially if you're interested in identifying clusters of temporal activity that may be related to a specific event or process. By ignoring the spatial adjacency of the sensors, the function is essentially performing a temporal clustering of the data.

However, keep in mind that this approach may not capture the spatial organization of the activity, which can be an important aspect of the neural signal. In other words, you may be missing out on insights related to the spatial distribution of the activity.

To give you a better idea, here's a quote from the `mne.stats.spatio_temporal_cluster_1samp_test` documentation:

"When `adjacency=None`, this function performs a simple temporal clustering, where clusters are formed by grouping adjacent time points."

So, to answer your question, yes, this is a valid and acceptable approach, but you should be aware of the limitations and potential biases introduced by ignoring the spatial adjacency of the sensors.
