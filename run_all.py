"""Run every model in the toolkit with its example inputs and print results.

The Six Sigma Engineer -- Valuation Models
    python run_all.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
import valuation_models as sv


def main():
    current = None
    for e in sv.REGISTRY:
        if e["category"] != current:
            current = e["category"]
            print("\n" + "=" * 70)
            print(current.upper())
            print("=" * 70)
        out = e["func"](**e["kwargs"])
        scalars = [(k, v) for k, v in out.items() if isinstance(v, (int, float))]
        key, val = scalars[0] if scalars else next(iter(out.items()))
        if isinstance(val, float):
            val = round(val, 3)
        print(f"  {e['sheet']:<26} {e['title']:<30} {key} = {val}")
    print(f"\n{len(sv.REGISTRY)} models executed.")


if __name__ == "__main__":
    main()
