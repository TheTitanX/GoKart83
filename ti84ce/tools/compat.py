"""Create a top-aligned backup for calculators that reject Output on row 9."""
import re
import ce


def backup(source):
    source = source.replace('Output(2,6,"                ")\n', '')
    # The shared animation takes its center row from H.
    source = re.sub(r'(?m)^([567])→H$', lambda m: f'{int(m[1])-1}→H', source)
    return re.sub(r'Output\(([2-9]),', lambda m: f'Output({int(m[1])-1},', source)


def build():
    folder = ce.ROOT / 'compat'
    folder.mkdir(exist_ok=True)
    name = 'GOKARTCE'
    original = (ce.ROOT / 'src/GOKARTCE.tibasic').read_text(encoding='utf-8')
    source = backup(original)
    binary = ce.build(name, source, b'GoKart CE v2.2 8R GOKARTCE'.ljust(42, b'\0'))
    ce.verify(binary, name, source)
    (folder / 'GOKARTCE.tibasic').write_bytes(source.encode())
    (folder / 'GOKARTCE.8xp').write_bytes(binary)


if __name__ == '__main__':
    build()
