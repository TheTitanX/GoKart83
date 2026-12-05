"""Build or verify GoKart v2.1 for the original TI-82."""

import argparse
from pathlib import Path

from gokart_codec import TOKENS, encode, pack_program

# https://merthsoft.com/linkguide/ti82/tokens.html
# Retain the shared single-byte tokens and override the TI-82 spellings.
TI82_TOKENS = {
    token: spelling
    for token, spelling in TOKENS.items()
    if len(token) == 1 and token not in (b'\x0e', b'\x2d')
}
TI82_TOKENS.update({
    b'\x07': ']',
    b'\x75': 'FullScreen',
    b'\xab': 'rand',
    b'\xb1': 'int ',
    b'\xba': 'fPart ',
    b'\xd8': 'Pause',
})
REVERSE = sorted(
    ((spelling, token) for token, spelling in TI82_TOKENS.items()),
    key=lambda entry: -len(entry[0]),
)
HEADER = b'**TI82**\x1a\x0a\x00' + b'GoKart v2.1 for TI-82'.ljust(42, b'\0')
VARIABLE_HEADER = b'\x05GOKART\0\0'  # Editable program, eight-byte name field.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('build', 'verify'))
    parser.add_argument('source', type=Path)
    parser.add_argument('binary', type=Path)
    args = parser.parse_args()

    source = args.source.read_text(encoding='utf-8').removesuffix('\n')
    binary = pack_program(HEADER, VARIABLE_HEADER, encode(source, REVERSE))
    if args.action == 'build':
        args.binary.write_bytes(binary)
    elif args.binary.read_bytes() != binary:
        raise SystemExit('Source and TI-82 binary differ')
    else:
        print('Verified: source matches the TI-82 binary and its checksum')


if __name__ == '__main__':
    main()
