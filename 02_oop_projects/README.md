# TV Remote

A small Python object-oriented program that models a TV remote and demonstrates basic class behavior.

## Code structure

- `TVRemote`: represents a remote control.
- `__init__(color, size, brand)`: initializes a remote with color, size, and brand.
- `self.color`, `self.size`, `self.brand`: instance attributes that store the remote's properties.
- `change_channel(direction)`: accepts `"up"` or `"down"` and prints the corresponding channel action.
- `change_volume(direction)`: accepts `"up"` or `"down"` and prints the corresponding volume action.
- `tv_remote`: the `TVRemote` instance created and used by the script.

## Behavior

- Creating a remote stores its supplied attributes.
- Unknown method arguments do not produce an output.
- Channel and volume commands print status messages to the terminal.

## Run

From this directory, execute:

```bash
python3 02_tv_remote.py
```

## Example output

```text
Black
Large
Samsung
Next Channel
Volume Decreased
```
