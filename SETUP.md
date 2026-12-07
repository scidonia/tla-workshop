# Setup and reproducible runs

Run commands from the repository root. Python code uses the standard library only.

This is the `main` participant and LLM task branch. The reference TLA+ model, TLC runner, TLC evidence, facilitator materials, and outline are on the `reference` branch.

## Requirements

- Python 3.11 or later. On Windows substitute `py -3` for `python3`.
- Java 11 or later. Check `java -version`.
- TLC from TLA+ tools release **v1.7.4**, pinned for this pack.
- Optional: Nix with flakes, which provides Python, Java, and the pinned jar.
- Optional: VS Code with the TLA+ extension. CLI commands below are the reference route.

This repository does not commit `tools/tla2tools.jar`. With Nix, `nix develop` sets `TLA_JAR` to the pinned TLA+ tools 1.7.4 jar from nixpkgs. Without Nix, run `python3 tools/setup_tla.py` to download and verify the jar into `tools/tla2tools.jar`. On the `reference` branch, the runner also honours an absolute `TLA_JAR` path; other versions may report different counts or traces.

## Without Nix

Install Python 3.11+ and Java 11+. From the repository root:

```sh
python3 tools/setup_tla.py
```

The script downloads the pinned TLA+ tools v1.7.4 jar to
`tools/tla2tools.jar`, verifies the SHA-256 from `tools/TLC-SHA256.txt`, and
prints the path. It uses Python's standard library; no Nix, curl or wget is
required. Re-running is safe; use `--force` to replace a corrupt jar. For a
mirror, pass `--url <url>`; the pinned hash is still checked.

## Preflight

With Nix:

```sh
nix develop
```

Without Nix, run `python3 tools/setup_tla.py` once. Then, inside the shell (or
in a normal shell with Python, Java, and the jar available):

```sh
python3 --version
java -version
python3 code/starter.py --schedule sequential
python3 code/starter.py --schedule forced
python3 code/reservation.py --mode fixed --schedule forced
python3 -m unittest discover -s code -v
```

Run the TLC cases on the `reference` branch: `python3 tools/run_tlc.py all`.

The same Python checks are available as a flake check: `nix build .#checks.<system>.default`, for example `nix build .#checks.x86_64-linux.default`. The `reference` branch's check also runs the TLC cases.

`starter.py --schedule forced` should print `OVERSOLD`. This is an expected demonstration, not a setup error. Its exit code is zero because the outcome is returned as data. Tests assert that the buggy case fails its safety predicate. On the `reference` branch, `run_tlc.py` verifies the expected invariant failure for the buggy case and exits nonzero on unexpected output.

### Raw TLC commands

On the `reference` branch, from `models/`:

```sh
java -cp ../tools/tla2tools.jar tlc2.TLC -workers 1 -config buggy.cfg Reservation.tla
java -cp ../tools/tla2tools.jar tlc2.TLC -workers 1 -config fixed.cfg Reservation.tla
java -cp ../tools/tla2tools.jar tlc2.TLC -workers 1 -config fixed-3clients.cfg Reservation.tla
java -cp ../tools/tla2tools.jar tlc2.TLC -workers 1 -config live.cfg Reservation.tla
```

On `main`, write your own module and configuration and invoke TLC directly.

Inside `nix develop`, substitute `"$TLA_JAR"` for `../tools/tla2tools.jar`.

The first raw command intentionally returns an invariant error. Do not chain it with `&&` and assume later commands will run. The runner handles expected failure explicitly.

### VS Code

On the `reference` branch, open `models/Reservation.tla`. Use the extension's model-check command and select the intended `.cfg` when prompted. If configuration selection differs in your extension release, use the raw CLI. Do not accidentally check `fixed.cfg` while demonstrating the bug.

## Schedule modes

- `sequential`: send the next request only after receiving the previous reply. It conceals this race.
- `natural`: let audit calls yield without a gate. Useful exploration, but not the reproducibility contract.
- `forced`: hold eligible handlers at audit until all clients arrive. Positive capacity is required. This deterministically makes every client check before any can commit.

The gate lives in the test audit dependency. The service is not repaired by the gate. A different repair that takes a lock around audit will deadlock with this all-clients gate; test that alternative with a suitable scheduler rather than changing the model to hide the blockage.

## Offline and troubleshooting

No LLM is required. Use the reference model from the `reference` branch after attempting the worksheet. Once the jar is present, TLC is available offline. Python's ten-second watchdog reports mistakes such as a stranded gate instead of hanging the workshop. If Java fails, use saved TLC output while the facilitator runs the model. TLC writes disposable state directories; the runner uses a temporary metadata directory.
