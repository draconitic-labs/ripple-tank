# Ripple Tank

Draw a barrier with two openings and watch the waves interfere. Move a probe to measure the surface height, change the depth on one side, or save the tank and resume the experiment later.

[Open the browser app](https://draconitic.com/labs/ripple-tank) · [Browse releases](https://github.com/draconitic-labs/ripple-tank/releases)

One Rust engine models gravity and surface tension in the Qt app, browser and CLI. Adjust drag, boundaries and coherent sources in physical units. [Numerics](docs/NUMERICS.md) explains the staggered mesh, velocity Verlet integration and what the measurements mean.

## Downloads

Choose a file from [v0.1.1](https://github.com/draconitic-labs/ripple-tank/releases/tag/v0.1.1).

| To use | Download |
| --- | --- |
| Fedora 44 x86_64 desktop, CLI and optional installer | `ripple-tank-0.1.1-fedora44-x86_64-desktop.tar.gz` |
| Just the Fedora 44 x86_64 CLI | `ripple-tank-0.1.1-fedora44-x86_64-cli.tar.gz` |
| Browser app on your own machine | `ripple-tank-0.1.1-web.zip` |
| Source at the release commit | `ripple-tank-0.1.1-source.zip` |

Download `SHA256SUMS` into the same directory. Run `sha256sum -c --ignore-missing SHA256SUMS` and check that each archive you downloaded reports `OK`.

## Fedora desktop

The archive includes Python, Qt, the Rust library and their licences. Run the app directly.

```sh
tar -xzf ripple-tank-0.1.1-fedora44-x86_64-desktop.tar.gz
cd ripple-tank-0.1.1-fedora44-x86_64-desktop
./ripple-tank/ripple-tank
```

Run `python3 install.py` to install under `~/.local/opt/flintglade-ripple` and add a menu entry. `python3 install.py --uninstall` removes both, keeps your experiments and modified files, and reports any remaining directory.

Use `--prefix` and `--applications-dir` to choose separate install locations. Spaces work. The installer rejects percent signs, double quotes, backslashes, dollar signs and backticks because they have special meanings in desktop launch commands.

See [VERIFICATION.md](VERIFICATION.md) for the tested platform and measurements. Other operating systems remain unverified.

## Run the browser app locally

Extract the web ZIP. From the directory containing `web/`, start a local server.

```sh
python3 -m http.server --bind 127.0.0.1 --directory web 8080
```

Open [localhost on port 8080](http://127.0.0.1:8080/). The simulation runs in a WebAssembly worker. Opening, saving and exporting CSV files all stay on your machine.

## Standalone CLI

Run these commands in `ripple-tank-0.1.1-fedora44-x86_64-cli/` or the extracted desktop directory. Choose unused filenames. `ripple` refuses to overwrite files.

```sh
./ripple new double-slit initial.ripple.json
./ripple run initial.ripple.json 2000 evolved.ripple.json field.csv
./ripple inspect evolved.ripple.json
./ripple bench 200 120 2000
```

Check `inspect` for 2,000 steps. The new state is in `evolved.ripple.json` and the field in `field.csv`. `bench` measures performance separately.

You can pass a JSON configuration file as the last argument to `new`. For batch runs, `ripple serve` reads one JSON command per line and writes one response per line. See the [interface contract](docs/IMPLEMENTATION-CONTRACT.md).

A saved state includes units, model parameters, velocities, geometry, sources, intensity, time and step count. Ripple Tank checks file sizes and validates imported arrays before replacing the active tank.

## Build from source

Use Rust 1.96.1, Node 22 and Python 3 with your distribution’s PySide6 or `PySide6==6.11.1`. Python loads the Rust library through `ctypes`, so you can build without Qt development tools.

Run these commands from the repository root. The CLI builds as `target/release/flintglade-ripple`. Close the desktop window to return to the terminal.

```sh
cargo build --release --locked
cargo test --release --locked
cargo clippy --all-targets --locked -- -D warnings
python3 desktop/ripple.py
```

### Build the browser app and check both interfaces

```sh
rustup target add wasm32-unknown-unknown
cargo build --release --locked --lib --target wasm32-unknown-unknown
cp target/wasm32-unknown-unknown/release/flintglade_ripple.wasm web/ripple.wasm
node scripts/verify-wasm.mjs
python3 scripts/verify-desktop.py
python3 scripts/verify-import-controls.py
python3 -m http.server --bind 127.0.0.1 --directory web 8080
```

Edit `web/workspace.html`. The build script refreshes the standalone wrapper. Its `--site-path /path/to/isolated/site-checkout` option copies just that wrapper and the Ripple Tank assets. Deployment and the site's Content Security Policy require separate review.

### Package the Fedora desktop app

Start with a clean, reviewed checkout and Fedora's PySide6 and Qt packages.

```sh
python3 -m venv --system-site-packages .packaging
.packaging/bin/python -m pip install -r requirements-build.txt
python3 scripts/build.py --desktop
.packaging/bin/python scripts/package.py
```

The packaging scripts use PyInstaller 6.22.3 with `--onedir --add-binary target/release/libflintglade_ripple.so:. desktop/ripple.py`. You can replace the dynamic Qt libraries and the Rust library independently.

The package records RPM versions, source RPM locations, licence texts, Rust dependency checksums and binary hashes. Builds with different Fedora toolchains can produce different bytes.

## Licence

Ripple Tank uses the MIT licence. The bundled runtimes keep their own licences. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
