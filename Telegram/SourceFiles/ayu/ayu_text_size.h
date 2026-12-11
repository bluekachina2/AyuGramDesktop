// Message text size multiplier, applied while the style system initializes.
#pragma once

#include <algorithm>
#include <cmath>

namespace AyuTextSize {

[[nodiscard]] inline int &Percent() {
	static auto value = 100;
	return value;
}

inline void Set(int percent) {
	Percent() = std::clamp(percent, 50, 300);
}

[[nodiscard]] inline int Scaled(int px) {
	return std::max(1, int(std::lround(px * (Percent() / 100.))));
}

} // namespace AyuTextSize
