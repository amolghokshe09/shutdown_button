"""Exercise only stub commands; never contact systemd or open a dialog."""
from pathlib import Path
import os, subprocess, tempfile

script = Path(__file__).with_name('confirm-shutdown')
assert script.is_file(), 'confirmation helper missing'
with tempfile.TemporaryDirectory() as d:
    root = Path(d)
    for name, body in [('systemctl', 'printf "%s\\n" "$*" >> "$LOG"'), ('zenity', 'exit "$ANSWER"')]:
        stub = root / name
        stub.write_text('#!/bin/sh\n' + body + '\n')
        stub.chmod(0o700)
    log = root / 'log'
    for answer in ['1', '5', '0', 'missing']:
        log.unlink(missing_ok=True)
        if answer == 'missing':
            (root / 'zenity').unlink()
        subprocess.run(['/bin/sh', script], env={'PATH': d, 'LOG': str(log), 'ANSWER': answer}, capture_output=True)
        assert (log.read_text() if log.exists() else '') == ('poweroff\n' if answer == '0' else '')
print('PASS: confirm, cancel, dialog error, and missing dialog (isolated PATH)')
