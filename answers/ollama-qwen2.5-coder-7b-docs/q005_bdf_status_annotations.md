To parse the status channel of a BDF file correctly in MNE-Python, you can use the `mne.find_events` function. The status channel typically contains information about the state of the device, such as whether the CMS is in or out of range, whether the battery is low, etc. The status channel is encoded in 16-bit format, and the first 16 bits contain the actual trigger codes, while the last 8 bits contain system codes.

Here's how you can use `mne.find_events` to parse the status channel:

1. **Read the BDF file using `mne.io.read_raw_bdf`:**

   ```python
   import mne

   raw = mne.io.read_raw_bdf('path_to_your_file.bdf')
   ```

2. **Find events in the status channel using `mne.find_events`:**

   The status channel is often labeled 'status' or 'trigger'. You can specify this channel in the `stim_channel` parameter of `mne.find_events`.

   ```python
   events, event_ids, event_desc = mne.find_events(raw, stim_channel='status', output='onset')
   ```

3. **Filter out the system codes and keep only the trigger codes:**

   The system codes are in the upper 8 bits of the status channel, and the trigger codes are in the lower 16 bits. You can use a bitwise AND operation to filter out the system codes.

   ```python
   trigger_codes = events[:, 2] & (2**16 - 1)
   ```

4. **Analyze the trigger codes:**

   You can now analyze the trigger codes to understand the state of the device at different times. For example, you can check for specific trigger codes that indicate a change in the CMS state.

   ```python
   cms_bit = 20  # Example bit for CMS status
   cms_high = (trigger_codes & (1 << cms_bit)) != 0
   ```

5. **Plot the events for visualization:**

   You can also plot the events to visualize when specific triggers occur.

   ```python
   raw.plot_events(events)
   ```

By following these steps, you can correctly parse and analyze the status channel of a BDF file using MNE-Python.
