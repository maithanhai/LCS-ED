import random
from pathlib import Path
import pandas as pd
from scripts.config import SMALL_SIZES, LARGE_SIZES, SEED, KINDS, TESTS_PER_KIND, ALPHABET


def main():
    project_dir = Path(__file__).resolve().parent.parent
    output_dir = project_dir / "tests" / "generated"
    output_dir.mkdir(parents=True, exist_ok=True)
    for old_file in output_dir.iterdir():
        if old_file.is_file():
            old_file.unlink()

    manifest = []
    middle = len(ALPHABET) // 2
    left_alphabet = ALPHABET[:middle]
    right_alphabet = ALPHABET[middle:]
    for n in SMALL_SIZES + LARGE_SIZES:
        disjoint_pairs = set()
        for kind in KINDS:
            for index in range(1, TESTS_PER_KIND + 1):
                seed = SEED + len(manifest)
                rng = random.Random(seed)

                if kind == "disjoint":
                    while True:
                        x = "".join(rng.choice(left_alphabet) for _ in range(n))
                        y = "".join(rng.choice(right_alphabet) for _ in range(n))
                        pair = (x, y)
                        if pair not in disjoint_pairs:
                            disjoint_pairs.add(pair)
                            break
                else:
                    x = "".join(rng.choice(ALPHABET) for _ in range(n))
                    y = x if kind == "identical" else "".join(rng.choice(ALPHABET) for _ in range(n))

                test_id = f"n{n}_{kind}_{index}"
                path = output_dir / f"{test_id}.txt"
                path.write_text(f"{x}\n{y}\n", encoding="utf-8")

                manifest.append({
                    "id": test_id,
                    "regime": "small" if n in SMALL_SIZES else "large",
                    "kind": kind,
                    "m": len(x),
                    "n": len(y),
                    "seed": seed,
                    "path": path.relative_to(project_dir).as_posix(),
                })

    manifest_path = output_dir / "manifest.csv"
    pd.DataFrame(manifest).to_csv(manifest_path, index=False, encoding="utf-8")
    print(f"Đã sinh {len(manifest)} bộ dữ liệu -> {manifest_path}")


if __name__ == "__main__":
    main()
