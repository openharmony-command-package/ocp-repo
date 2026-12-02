#!/usr/bin/env python3
"""Build reviewed formulas with the separate OCP packaging toolkit."""
import argparse
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys

from validate import validate

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ocp-root', type=Path, required=True)
    parser.add_argument('--abi', choices=['arm64-v8a', 'x86_64', 'armeabi-v7a'], default='arm64-v8a')
    parser.add_argument('--tool', action='append', help='Build only this tool; repeat to select several')
    parser.add_argument('--version', help='Select a version when building exactly one tool')
    parser.add_argument('--dry-run', action='store_true', help='Validate and print the build plan without assembling')
    signing = parser.add_mutually_exclusive_group()
    signing.add_argument('--debug-udid', help='Emulator UDID, not its HDC target')
    signing.add_argument('--signed-hap', type=Path, help='Trusted signed HAP for one tool')
    args = parser.parse_args()
    toolkit = args.ocp_root.expanduser().resolve()
    command = toolkit / 'scripts/ocp.py'
    if not command.is_file():
        parser.error('--ocp-root must contain scripts/ocp.py')
    tap = json.loads((ROOT / 'tap.json').read_text())['name']
    if not re.fullmatch(r'[a-z][a-z0-9_]*', tap):
        parser.error('Invalid tap namespace')
    formulas = sorted((ROOT / 'installer').glob('*/component.json'))
    names = {json.loads(path.read_text())['name'] for path in formulas}
    if args.tool and not set(args.tool).issubset(names):
        parser.error('Requested tool is not in this repository')
    if args.tool:
        formulas = [path for path in formulas if json.loads(path.read_text())['name'] in args.tool]
    if not formulas:
        parser.error('No formulas selected')
    if (args.version or args.signed_hap) and len(formulas) != 1:
        parser.error('--version and --signed-hap require exactly one selected tool')
    for config in formulas:
        component = json.loads(config.read_text())
        version = args.version or component['version']
        if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', version):
            parser.error('Version must contain three numeric segments')
        selected = config if version == component['version'] else config.parent / 'versions' / (version + '.json')
        validate(selected)
        metadata = json.loads(selected.read_text())
        if 'assets' in metadata:
            if args.abi not in metadata['assets']:
                parser.error(f"{component['name']} {version} has no {args.abi} resource")
        elif 'source_dir' in metadata:
            source_path = Path(metadata['source_dir'].format(abi=args.abi)).expanduser()
            if not source_path.is_absolute():
                source_path = toolkit / source_path
            if not args.dry_run and not source_path.is_dir():
                parser.error(f"{component['name']} {version} has no {args.abi} source directory: {source_path}")
        argv = [sys.executable, str(command), 'bottle', component['name'], '--version', version,
                '--tap', tap, '--config', str(config), '--abi', args.abi]
        if args.debug_udid:
            argv += ['--debug-udid', args.debug_udid]
        elif args.signed_hap:
            argv += ['--signed-hap', str(args.signed_hap.expanduser().resolve())]
        if args.dry_run:
            print(shlex.join(argv))
        else:
            subprocess.run(argv, cwd=toolkit, check=True)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f'ocp-repo: {error}', file=sys.stderr)
        sys.exit(1)
