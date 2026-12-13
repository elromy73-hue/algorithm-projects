import heapq
import struct
from collections import Counter


def build_codes(freq):
    heap = [(count, symbol, {symbol: ""}) for symbol, count in freq.items()]
    heapq.heapify(heap)
    if len(heap) == 1:
        return {heap[0][1]: "0"}
    while len(heap) > 1:
        count1, order1, codes1 = heapq.heappop(heap)
        count2, order2, codes2 = heapq.heappop(heap)
        merged = {s: "0" + c for s, c in codes1.items()}
        merged.update({s: "1" + c for s, c in codes2.items()})
        heapq.heappush(heap, (count1 + count2, min(order1, order2), merged))
    return heap[0][2] if heap else {}


def compress(data):
    freq = Counter(data)
    codes = build_codes(freq)
    bits = "".join(codes[byte] for byte in data)
    padding = (8 - len(bits) % 8) % 8
    bits += "0" * padding
    body = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))

    header = struct.pack(">HB", len(freq), padding)
    for symbol, count in freq.items():
        header += struct.pack(">BI", symbol, count)
    return header + body


def decompress(blob):
    size, padding = struct.unpack_from(">HB", blob, 0)
    offset = 3
    freq = {}
    for _ in range(size):
        symbol, count = struct.unpack_from(">BI", blob, offset)
        freq[symbol] = count
        offset += 5

    lookup = {code: symbol for symbol, code in build_codes(freq).items()}
    bits = "".join(f"{byte:08b}" for byte in blob[offset:])
    bits = bits[:len(bits) - padding]

    result = bytearray()
    current = ""
    for bit in bits:
        current += bit
        if current in lookup:
            result.append(lookup[current])
            current = ""
    return bytes(result)
