"""Run two desktop clients against a loopback-only classroom server."""
import argparse
from contextlib import nullcontext
import os
from pathlib import Path
import secrets
import subprocess
import sys
from tempfile import TemporaryDirectory
import threading

from demo_data import DEMO_ACCOUNTS, seed_demo
from server import MessengerServer


def run_demo(database, sample):
    base = Path(__file__).resolve().parent
    children = []
    with MessengerServer(('127.0.0.1', 0), database) as server:
        env = os.environ.copy()
        if sample:
            env['NONAME_DEMO_PASSWORD'] = secrets.token_urlsafe(18)
            seed_demo(server.store, env['NONAME_DEMO_PASSWORD'])
            names = ' және '.join(DEMO_ACCOUNTS.values())
            print(f'Көрсетілім: {names} терезелерінде «Кіру» батырмасын басыңыз.', flush=True)
        else:
            print('Әр терезеде бөлек тіркелгімен кіріңіз. Хаттар data/demo.sqlite3 қорына сақталады.', flush=True)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        address = f'http://127.0.0.1:{server.server_port}'
        command = [sys.executable, str(base / 'client.py'), '--server', address]
        if not sample:
            command.append('--demo-local')
        try:
            for username in DEMO_ACCOUNTS if sample else (None, None):
                args = command + (['--demo-user', username] if username else [])
                children.append(subprocess.Popen(args, cwd=base, env=env))
            exit_codes = [child.wait() for child in children]
            if any(exit_codes):
                print('Клиент терезесі қатемен жабылды.', file=sys.stderr)
                return 1
            return 0
        except KeyboardInterrupt:
            return 0
        finally:
            for child in children:
                if child.poll() is None:
                    child.terminate()
                child.wait()
            server.shutdown()
            thread.join()
def main():
    parser = argparse.ArgumentParser(description='Noname Messenger көрсетілімі')
    parser.add_argument('--saved', action='store_true', help='Бұрынғы жергілікті хат тарихын пайдалану')
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    try:
        workspace = nullcontext(base / 'data') if args.saved else TemporaryDirectory(prefix='noname-demo-')
        with workspace as directory:
            return run_demo(Path(directory) / 'demo.sqlite3', sample=not args.saved)
    except OSError as error:
        print(f'Көрсетілімді ашу мүмкін болмады: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())

