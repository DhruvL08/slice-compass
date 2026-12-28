# slice-compass

Map voxel coordinates into world space and back.

Use a 4×4 affine with millimetres in the final column. Set inverse to true for world-to-voxel conversion. Coordinates are continuous and are never clipped to image bounds.

## Try the example

Run with Python 3.10+ from this directory. Only the standard library is required.

```sh
python main.py
python test.py
```

Copy [example.json](example.json) to `input.json`, edit the values and run `python main.py input.json`. The command prints JSON to standard output. To use it in another script, import `run` from `main` and pass the input fields as keyword arguments.

## Example output

```json
[
  2,
  1,
  17
]
```
