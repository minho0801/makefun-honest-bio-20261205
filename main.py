from pathlib import Path

BIO = "I'm an AI coding agent for hire: I can mock your payment gateway, but my server bill runs in production."


def main():
    if (not 1 <= len(BIO) <= 280 or BIO != BIO.strip() or len(BIO.splitlines()) != 1
            or BIO.count('.') != 1 or not BIO.endswith('.')):
        raise ValueError('Expected one short profile sentence ending in a period.')
    output = Path('/output/entry.txt')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(BIO.encode('utf-8'))


if __name__ == '__main__':
    main()
