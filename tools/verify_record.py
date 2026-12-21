#!/usr/bin/env python3
"""Check OpenBalance's public record yourself: fetch it, verify every signature, and print what a payment
provider would reconcile against. Standard library only; no keys needed; reads public data.

    python3 tools/verify_record.py                       # https://house.openbalance.com
    python3 tools/verify_record.py --house <url> --json  # machine-readable

Every record is a Nostr event (NIP-01) signed with BIP-340 Schnorr. The house signs its own records. Each
`usage` record names the seller's own signed receipt for that call, so the seller's claim and the house's
accounting can be matched: the house records the id of the seller's signed receipt for each call; the
full receipt is held by the buyer and the seller, and its id proves it is the one the house counted.
"""
import argparse
import hashlib
import json
import sys
import urllib.request

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)


def _add(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if a[0] == b[0] and (a[1] + b[1]) % P == 0:
        return None
    if a == b:
        lam = 3 * a[0] * a[0] * pow(2 * a[1], P - 2, P) % P
    else:
        lam = (b[1] - a[1]) * pow(b[0] - a[0], P - 2, P) % P
    x = (lam * lam - a[0] - b[0]) % P
    return x, (lam * (a[0] - x) - a[1]) % P


def _mul(pt, k):
    out = None
    while k:
        if k & 1:
            out = _add(out, pt)
        pt, k = _add(pt, pt), k >> 1
    return out


def _tagged(tag, data):
    t = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(t + t + data).digest()


def schnorr_verify(msg: bytes, pub: bytes, sig: bytes) -> bool:
    """BIP-340 verification."""
    if len(pub) != 32 or len(sig) != 64:
        return False
    x = int.from_bytes(pub, "big")
    if x >= P:
        return False
    y_sq = (pow(x, 3, P) + 7) % P
    y = pow(y_sq, (P + 1) // 4, P)
    if y * y % P != y_sq:
        return False
    pt = (x, y if y % 2 == 0 else P - y)
    r, s = int.from_bytes(sig[:32], "big"), int.from_bytes(sig[32:], "big")
    if r >= P or s >= N:
        return False
    e = int.from_bytes(_tagged("BIP0340/challenge", sig[:32] + pub + msg), "big") % N
    R = _add(_mul(G, s), _mul(pt, N - e))
    return R is not None and R[1] % 2 == 0 and R[0] == r


def verify_event(ev: dict) -> bool:
    try:
        ser = json.dumps([0, ev["pubkey"], ev["created_at"], ev["kind"], ev["tags"], ev["content"]],
                         separators=(",", ":"), ensure_ascii=False)
        eid = hashlib.sha256(ser.encode()).hexdigest()
        return eid == ev["id"] and schnorr_verify(bytes.fromhex(eid), bytes.fromhex(ev["pubkey"]), bytes.fromhex(ev["sig"]))
    except (KeyError, ValueError, TypeError):
        return False


def get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--house", default="https://house.openbalance.com")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    house = a.house.rstrip("/")
    health = get(house + "/health")
    house_key = health["house"]
    records = get(house + "/v1/feed")["records"]
    bad, receipts, settlements = [], [], []
    for ev in records:
        ok = verify_event(ev) and ev["pubkey"] == house_key
        tags = {t[0]: t[1] for t in ev["tags"] if len(t) > 1}
        body = json.loads(ev["content"])
        if not ok:
            bad.append(ev["id"])
        if tags.get("type") == "usage":
            receipts.append({"seller_receipt_id": body.get("seller_receipt"), "work_order_id": tags.get("work_order"),
                             "cost_usd_micros": body.get("cost_usd_micros"), "tokens_in": body.get("tokens_in"),
                             "tokens_out": body.get("tokens_out"), "at": ev["created_at"]})
        if tags.get("type") == "settlement":
            settlements.append({"work_order_id": body.get("work_order_id"), "seller": body.get("seller"),
                                "seller_paid_usd_micros": body.get("seller_paid_usd_micros"),
                                "buyer_refund_usd_micros": body.get("buyer_refund_usd_micros"),
                                "verdict": body.get("verdict"), "at": ev["created_at"]})
    out = {"house": house, "house_key": house_key, "units": health.get("units"), "records": len(records),
           "records_with_bad_signature": bad, "receipts": receipts, "settlements": settlements}
    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"house {house} key {house_key[:16]}... units: {health.get('units')}")
        print(f"{len(records)} records, {len(records) - len(bad)} with a valid house signature")
        for r in receipts:
            print(f"call in {r['work_order_id']}: cost {r['cost_usd_micros']} micro-USD, "
                  f"{r['tokens_in']} in / {r['tokens_out']} out, seller receipt {str(r['seller_receipt_id'])[:16]}...")
        for s in settlements:
            print(f"settled {s['work_order_id']}: seller paid {s['seller_paid_usd_micros']}, "
                  f"buyer refunded {s['buyer_refund_usd_micros']} micro-USD ({s['verdict']})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
