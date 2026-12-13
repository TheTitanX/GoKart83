"""GoKart CE development codec. Run from a GoKart83 checkout, Python 3.9+."""
import re
import sys
from pathlib import Path
from struct import pack, unpack_from

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "tools"))
import gokart_codec as original

# Keep the original codec untouched. TI-Toolkit/tokens 8X.xml, blob
# d7c593eb73b4ae0a0874c8ecdb5e4f75988d6c9e. Classic avoids a match in "CLASSIC".
TOKENS = {**original.TOKENS, b'\x75': 'Full', b'\xef\x38': 'Classic', b'\xbb\xd8': '|',
          b'\xef\x96': 'Wait '}
# Readable source has no significant trailing spaces after Pause.
TOKENS.update({b'\x6d': '≤', b'\xd8': 'Pause'})
REVERSE = sorted(((text, k) for k, text in TOKENS.items()), key=lambda t: -len(t[0]))
PREFIX = {k[0] for k in TOKENS if len(k) == 2}
MAGIC = b'**TI83F*\x1a\x0a\x00'


def encode(source):
    return original.encode(source, REVERSE)


def decode(raw):
    i, source = 0, []
    while i < len(raw):
        key = raw[i:i + (2 if raw[i] in PREFIX else 1)]
        if key not in TOKENS:
            raise ValueError(f'Unknown token {key.hex()} at {i}')
        source.append(TOKENS[key])
        i += len(key)
    return ''.join(source)


def u16(value):
    return pack('<H', value)


def name_field(name):
    if not re.fullmatch('[A-Z][A-Z0-9]{0,7}', name):
        raise ValueError('Invalid GoKart program name')
    return name.encode('ascii').ljust(8, b'\0')


def build(name, source, comment=None):
    raw = encode(source)
    body = u16(len(raw)) + raw
    # Same editable, unarchived program metadata as the supplied test file.
    entry = u16(13) + u16(len(body)) + b'\x05' + name_field(name) + b'\0\0' + u16(len(body)) + body
    if comment is None:
        comment = ('GoKart CE v2.2 ' + name).encode('ascii').ljust(42, b'\0')
    if len(comment) != 42:
        raise ValueError('Invalid comment length')
    return MAGIC + comment + u16(len(entry)) + entry + u16(sum(entry) & 65535)


def parse(data, name):
    def word(at):
        return unpack_from('<H', data, at)[0]
    if len(data) < 76 or not data.startswith(MAGIC):
        raise ValueError('Invalid 8xp header')
    if word(53) != len(data)-57 or word(55) != 13 or word(57) != word(70):
        raise ValueError('Invalid section or entry length')
    if word(57) != len(data)-74 or word(72) != len(data)-76:
        raise ValueError('Invalid variable or program length')
    if data[59:70] != b'\x05' + name_field(name) + b'\0\0':
        raise ValueError('Unexpected program metadata')
    if word(-2) != sum(data[55:-2]) & 65535:
        raise ValueError('Checksum mismatch')
    return data[74:-2]


def verify(data, name, source=None):
    raw = parse(data, name)
    decoded = decode(raw)
    if source is not None and decoded != source:
        raise ValueError('Decoded source does not match')
    if build(name, decoded, data[11:53]) != data:
        raise ValueError('File does not round-trip')
    return decoded


def main():
    import argparse
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action', choices=['build', 'verify', 'decode'])
    cli.add_argument('binary', type=Path, nargs='?')
    args = cli.parse_args()
    if args.action == 'decode':
        if not args.binary:
            cli.error('decode requires an .8xp file')
        data = args.binary.read_bytes()
        name = data[60:68].rstrip(b'\0').decode('ascii')
        sys.stdout.buffer.write(verify(data, name).encode('utf-8'))
        return
    if args.binary:
        cli.error('only decode takes a file argument')
    sources = sorted((ROOT / 'src').glob('*.tibasic'))
    if not sources:
        raise SystemExit('No TI-BASIC sources found')
    for path in sources:
        source = path.read_text(encoding='utf-8')
        target = ROOT / 'build' / (path.stem + '.8xp')
        if args.action == 'build':
            data = build(path.stem, source)
            verify(data, path.stem, source)
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(data)
        data = target.read_bytes()
        verify(data, path.stem, source)
        print(f'{target.name}  {len(data)} bytes  checksum {unpack_from("<H", data, -2)[0]:04X}  round-trip OK')


if __name__ == '__main__':
    main()
