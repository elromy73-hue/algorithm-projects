# Mini ZIP

A small file compressor based on Huffman coding. It works on raw bytes, so any file and any language is fine.

## Run

```bash
python minizip.py compress sample.txt sample.huff
python minizip.py decompress sample.huff restored.txt
python -m unittest
```

On `sample.txt`: 4280 bytes to 2448 bytes (42.8% saved).

## File format

| part | size |
|---|---|
| number of symbols | 2 bytes |
| padding bits | 1 byte |
| symbol + count, repeated | 5 bytes each |
| encoded data | rest of the file |

Very small or random files can get bigger because of the frequency table.
