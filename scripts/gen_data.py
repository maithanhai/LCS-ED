import random

import pandas as pd

from scripts.config import ALPHABET, DATA_DIR, KINDS, LARGE_SIZES, ROOT, SEED, SMALL_SIZES, TESTS_PER_KIND


def sample(rng, alphabet, size):
    return "".join(rng.choice(alphabet) for _ in range(size))


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for n in SMALL_SIZES + LARGE_SIZES:
        for kind in KINDS:
            seen = set()
            for index in range(1, TESTS_PER_KIND + 1):
                seed = SEED + len(manifest)
                rng = random.Random(seed)
                while True:
                    if kind == "disjoint":
                        x = sample(rng, ALPHABET[:13], n)
                        y = sample(rng, ALPHABET[13:], n)
                    else:
                        x = sample(rng, ALPHABET, n)
                        y = x if kind == "identical" else sample(rng, ALPHABET, n)
                    if (x, y) not in seen:
                        seen.add((x, y))
                        break

                test_id = f"n{n}_{kind}_{index}"
                path = DATA_DIR / f"{test_id}.txt"
                path.write_text(f"{x}\n{y}\n", encoding="utf-8", newline="\n")
                manifest.append({
                    "id": test_id,
                    "regime": "small" if n in SMALL_SIZES else "large",
                    "kind": kind,
                    "m": len(x),
                    "n": len(y),
                    "seed": seed,
                    "path": path.relative_to(ROOT).as_posix(),
                })

    manifest_path = DATA_DIR / "manifest.csv"
    pd.DataFrame(manifest).to_csv(manifest_path, index=False, encoding="utf-8", lineterminator="\r\n")
    print(f"Đã sinh {len(manifest)} bộ dữ liệu -> {manifest_path}")


if __name__ == "__main__":
    main()
