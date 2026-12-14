# Baukunst Wien

The original drawings use a 1000-unit em and coordinates measured up from the baseline. Regular follows the title. Light follows the byline. Both are static faces. The artwork is defined by the scripts, so rebuilding requires no raster inputs.

Run these commands from the parent of this directory with Python 3.13 and uv.

```sh
uv venv --python 3.13
uv pip install -r source/requirements.txt
.venv/bin/python source/build.py
.venv/bin/python source/editable.py
.venv/bin/python source/package.py
.venv/bin/python source/verify.py
```

The verification script also checks Core Text on macOS with the command-line developer tools. Registration is limited to the validation process.

To redraw the README banner (`specimen.png`) from the compiled web fonts, run `.venv/bin/python source/banner.py` after the build. It renders with headless Google Chrome on macOS.

Edit the Python paths here to regenerate the packages. To work in a font editor, use a separate copy of the UFO folders instead. Running the exporter again will regenerate those folders from the Python drawings.
