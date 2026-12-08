# Baal

Baal opens the YHWH terminal workspace in the framed layout with a navigation
grid, Places, and a file preview. It runs the native workspace from
[yhwh-shaddai](https://github.com/the-third-mountain/yhwh-shaddai).

```sh
yhwh install baal
yhwh baal ~/Documents
yhwh baal play -- first.mp4 second.mkv
```

Use F1 for help and F10 to quit. An active Linux console can use DRM/KMS,
and `--text` forces character cells. Existing Bash profiles and keybindings
continue to apply.

The `legacy` extra preserves the earlier Python workspace. From the Baal
checkout, run `python -m pip install '.[legacy]'` in the environment that
contains Shaddai. Start the legacy workspace with `yhwh baal legacy`.

The framed interface and legacy Python client come from
[the YHWH monorepo](https://github.com/yhwhs-sacred-landfill/yhwh-monolith/tree/e1df310/lib/shaddai).
