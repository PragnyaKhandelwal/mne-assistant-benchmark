To parse the status channel of a BDF file correctly in MNE-Python, you need to follow these steps:

1. First, ensure that you have the necessary libraries installed. You can install them using pip:
```
pip install mne
```

2. Import the necessary libraries:
```python
import mne
```

3. Load the BDF file using MNE-Python:
```python
file_path = 'path_to_your_bdf_file.bdf'
raw = mne.io.read_raw_bdf(file_path, preload=True)
```

4. Access the status channel data:
```python
status_channel = raw.get_data(picks='STATUS')
```

5. If the status channel contains multiple status bits, you can decode them using bitwise operations. For example, to decode the status bits:
```python
# Assuming the status channel is a single channel with binary data
status_bits = status_channel.flatten()
decoded_status = [bit & 0b1111 for bit in status_bits]  # Assuming only the last 4 bits are relevant
```

6. If the status channel contains ASCII characters, you can decode them using the `decode` method:
```python
status_channel = raw.get_data(picks='STATUS')
status_ascii = status_channel.flatten().decode('ascii')
```

7. Finally, you can use the decoded status data as needed. For example, you can print it:
```python
print(decoded_status)
```

By following these steps, you should be able to parse the status channel of a BDF file correctly in MNE-Python.
