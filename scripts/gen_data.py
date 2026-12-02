import pandas as pd
import random
from pathlib import Path
from scripts.config import (SMALL_SIZES,LARGE_SIZES,SEED,KINDS,
                    TESTS_PER_KIND,ALPHABET)
def main():
    project_dir = Path(__file__).resolve().parent.parent
    output_dir = project_dir/"tests"/"generated"
    output_dir.mkdir(parents=True, exist_ok=True)

    manifest = []
    for n in SMALL_SIZES + LARGE_SIZES:
        for kind in KINDS:
            for index in range(1, TESTS_PER_KIND + 1):
                seed = SEED + len(manifest)
                rng = random.Random(seed)

                x = "".join(rng.choice(ALPHABET) for _ in range(n))
                if kind == "random":
                    y = "".join(
                        rng.choice(ALPHABET) for _ in range(n)
                    )
                elif kind == "identical":
                    y = x
                else:
                    x = "A" * n
                    y = "C" * n

                test_id = f"n{n}_{kind}_{index}"
                path = output_dir / f"{test_id}.txt"

                # Dòng đầu là X, dòng thứ hai là Y.
                path.write_text(
                    x + "\n" + y + "\n",
                    encoding="utf-8",
                )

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
    manifest_df = pd.DataFrame(manifest)
    manifest_df.to_csv(manifest_path,index=False,encoding="utf-8")
    print(f"Đã sinh {len(manifest)} bộ dữ liệu.")
    print(f"Danh sách bộ dữ liệu: {manifest_path}")

if __name__ == "__main__":
    main()