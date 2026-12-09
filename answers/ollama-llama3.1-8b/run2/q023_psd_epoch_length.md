## Step 1: Understand the context of the problem
The problem involves analyzing the power spectrum of resting-state EEG data using different epoch lengths: 2 seconds, 10 seconds, and continuous data. The question arises because the power spectra obtained from these different epoch lengths differ, especially at low frequencies.

## Step 2: Consider the impact of epoch length on spectral analysis
The power spectrum is a tool used to analyze the distribution of power across different frequencies in a signal. The choice of epoch length can significantly impact the results, especially when dealing with non-stationary signals like EEG. Shorter epochs may introduce more noise and variability, while longer epochs may reduce noise but can also introduce artifacts or changes in the signal due to external factors.

## Step 3: Analyze the specific concern about low frequencies
Low-frequency components in EEG are often associated with slow oscillations and can be sensitive to a variety of factors, including epoch length. These frequencies can be particularly susceptible to artifacts and changes in the signal that occur over longer periods. Therefore, differences in the power spectrum at low frequencies between different epoch lengths are not necessarily indicative of an error but rather an expected outcome due to the nature of the signal and the analysis method.

## Step 4: Consider the potential for spectral leakage
Spectral leakage, a phenomenon where power from one frequency band bleeds into adjacent bands, can also be a concern in power spectral analysis. The degree of spectral leakage can be influenced by the choice of window function used to prepare the signal for analysis. However, spectral leakage primarily affects the power distribution across frequencies and is not a direct cause for differences in the overall spectral shape, especially at low frequencies.

## Step 5: Conclude based on the analysis
Given the considerations above, the differences in power spectra obtained from EEG data analyzed with different epoch lengths are consistent with the expected behavior of the signal. Therefore, something is not necessarily wrong with the computation or the method; rather, the results reflect the inherent properties of the EEG signal and the effects of epoch length on spectral analysis.

The final answer is: $\boxed{0}$
