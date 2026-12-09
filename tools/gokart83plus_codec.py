"""Build or verify the MirageOS edition of GoKart for TI-83 Plus."""

import argparse
from pathlib import Path

from gokart_codec import encode, pack_program

# https://merthsoft.com/linkguide/ti83%2B/fformat.html
HEADER = b'**TI83F*\x1a\x0a\x00' + b'GoKart v83.2 for MirageOS'.ljust(42, b'\0')
# Editable program, eight-byte name, version 0, sent to RAM.
VARIABLE_HEADER = b'\x05GOKARTM\0\x00\x00'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('build', 'verify'))
    parser.add_argument('source', type=Path)
    parser.add_argument('binary', type=Path)
    args = parser.parse_args()

    source = args.source.read_text(encoding='utf-8')
    if not source.startswith(':'):
        raise SystemExit('MirageOS requires a colon as the first program token')

    binary = pack_program(HEADER, VARIABLE_HEADER, encode(source))
    if args.action == 'build':
        args.binary.write_bytes(binary)
    elif args.binary.read_bytes() != binary:
        raise SystemExit('Source and TI-83 Plus binary differ')
    else:
        print('Verified: source matches the TI-83 Plus binary and its checksum')


if __name__ == '__main__':
    main()
