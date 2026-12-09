To obtain the epochs data without baseline correction, you can directly access the `_data` attribute of the `Epochs` object. This attribute contains the raw data before any baseline correction or preprocessing. Here's how you can do it:

```python
data = epochs._data
```

This `data` array will contain the epochs data exactly as recorded, without any baseline correction applied.
