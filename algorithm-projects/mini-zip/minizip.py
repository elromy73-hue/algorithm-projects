import argparse
from pathlib import Path

from huffman import compress, decompress


def main():
    parser = argparse.ArgumentParser(description="Small file compressor using Huffman coding")
    parser.add_argument("command", choices=["compress", "decompress"])
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()

    data = Path(args.input).read_bytes()
    result = compress(data) if args.command == "compress" else decompress(data)
    Path(args.output).write_bytes(result)

    print(f"{args.input}: {len(data)} bytes -> {args.output}: {len(result)} bytes")
    if args.command == "compress" and data:
        print(f"saved {100 * (1 - len(result) / len(data)):.1f}%")


if __name__ == "__main__":
    main()
