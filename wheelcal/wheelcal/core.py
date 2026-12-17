"""Straight-line encoder calibration and signed speed from cumulative ticks."""
import math


def calibrate(distance, left, right):
    if not math.isfinite(distance) or distance <= 0 or left <= 0 or right <= 0:
        raise ValueError("Use positive forward counts and a positive finite distance")
    return distance / left, distance / right


class Speed:
    def __init__(self, left_scale, right_scale, window=0.25):
        if not all(math.isfinite(x) and x > 0 for x in (left_scale, right_scale, window)):
            raise ValueError("Scales and window must be positive and finite")
        self.scales = left_scale, right_scale
        self.window = window
        self.samples = []

    def update(self, time, left, right):
        if not math.isfinite(time) or (self.samples and time <= self.samples[-1][0]):
            raise ValueError("Timestamps must be finite and strictly increasing")
        self.samples.append((time, left, right))
        while len(self.samples) > 2 and time - self.samples[1][0] >= self.window:
            self.samples.pop(0)
        start, l0, r0 = self.samples[0]
        if time - start < self.window:
            return None
        return ((left-l0)*self.scales[0] + (right-r0)*self.scales[1]) / (2*(time-start))
