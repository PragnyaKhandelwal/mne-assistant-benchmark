When you run `mne.stats.spatio_temporal_cluster_1samp_test` on sensor-level data with shape (n_subjects, n_times, n_channels) and set `adjacency=None`, the function will assume that all sensors are equally spaced and will form clusters based on this assumption.

In this scenario, the clusters are formed by considering each time point separately and then looking at neighboring sensors to form clusters. If two sensors are considered neighbors, they will be included in the same cluster. If not, they will be considered as separate clusters.

While this method is not as sophisticated as using an adjacency matrix, it can still be useful in many cases, especially when you don't have specific information about the sensor layout or when the sensors are evenly spaced.

However, it's important to note that this method may not be the most appropriate if your sensors are not evenly spaced or if you have specific information about the connectivity of your sensors. In these cases, it may be better to use an adjacency matrix to define the connectivity of your sensors.

In summary, setting `adjacency=None` in `mne.stats.spatio_temporal_cluster_1samp_test` will form clusters based on the assumption of equally spaced sensors, and this method may not be the most appropriate if your sensors are not evenly spaced or if you have specific information about the connectivity of your sensors.
