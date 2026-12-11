"""lerp

A parameter between two values should stay on the segment. lerp refuses t outside 0 and 1.

Standard library only. No network calls.
"""
def lerp(a, b, t):
    if not 0 <= t <= 1:
        raise ValueError("t out of range")
    return a + (b - a) * t

def main():
    print(lerp(0.0, 10.0, 0.25))
    print(lerp(0.0, 10.0, 1.0))


if __name__ == "__main__":
    main()
