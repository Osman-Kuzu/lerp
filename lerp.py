"""lerp

A parameter between two values should stay on the segment. lerp refuses t outside 0 and 1.

Standard library only. No network calls.
"""
import sys

def lerp(a, b, t):
    if not 0 <= t <= 1:
        raise ValueError("t out of range")
    return a + (b - a) * t


def smoothstep(a, b, t):
    if not 0 <= t <= 1:
        raise ValueError("t out of range")
    s = t * t * (3 - 2 * t)
    return a + (b - a) * s


def main():
    if len(sys.argv) > 1:
        try:
            a, b, t = (float(x) for x in sys.argv[1:])
            print(lerp(a, b, t))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python lerp.py A B T\n")
            raise SystemExit(2)
        return

    print(lerp(0.0, 10.0, 0.25))
    print(lerp(0.0, 10.0, 1.0))



if __name__ == "__main__":
    main()
