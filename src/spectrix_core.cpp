#include "spectrix_core.h"

namespace spectrix {

uint8_t clamp_byte(int value) {
    if (value < 0) return 0;
    if (value > 255) return 255;
    return static_cast<uint8_t>(value);
}

RGB hex_to_rgb(const std::string& hex) {
    std::string clean = hex;
    if (!clean.empty() && clean[0] == '#') {
        clean = clean.substr(1);
    }

    if (clean.length() == 3) {
        std::string expanded;
        for (char c : clean) {
            expanded += c;
            expanded += c;
        }
        clean = expanded;
    }

    if (clean.length() != 6) {
        return RGB(0, 0, 0);
    }

    unsigned int r_val, g_val, b_val;
    std::istringstream(clean.substr(0, 2)) >> std::hex >> r_val;
    std::istringstream(clean.substr(2, 2)) >> std::hex >> g_val;
    std::istringstream(clean.substr(4, 2)) >> std::hex >> b_val;

    return RGB(
        static_cast<uint8_t>(r_val),
        static_cast<uint8_t>(g_val),
        static_cast<uint8_t>(b_val)
    );
}

std::string rgb_to_hex(const RGB& color) {
    std::ostringstream ss;
    ss << "#"
       << std::hex << std::setfill('0') << std::setw(2) << static_cast<int>(color.r)
       << std::setw(2) << static_cast<int>(color.g)
       << std::setw(2) << static_cast<int>(color.b);
    return ss.str();
}

static double hue_convert(double p, double q, double t) {
    if (t < 0.0) t += 1.0;
    if (t > 1.0) t -= 1.0;
    if (t < 1.0 / 6.0) return p + (q - p) * 6.0 * t;
    if (t < 1.0 / 2.0) return q;
    if (t < 2.0 / 3.0) return p + (q - p) * (2.0 / 3.0 - t) * 6.0;
    return p;
}

HSL rgb_to_hsl(const RGB& color) {
    double r = color.r / 255.0;
    double g = color.g / 255.0;
    double b = color.b / 255.0;

    double mx = std::max({r, g, b});
    double mn = std::min({r, g, b});
    double h = 0.0, s = 0.0;
    double l = (mx + mn) / 2.0;

    if (mx != mn) {
        double d = mx - mn;
        s = l > 0.5 ? d / (2.0 - mx - mn) : d / (mx + mn);

        if (mx == r) {
            h = (g - b) / d + (g < b ? 6.0 : 0.0);
        } else if (mx == g) {
            h = (b - r) / d + 2.0;
        } else {
            h = (r - g) / d + 4.0;
        }
        h /= 6.0;
    }

    return HSL(h * 360.0, s, l);
}

RGB hsl_to_rgb(const HSL& color) {
    double h = color.h / 360.0;
    double s = color.s;
    double l = color.l;

    if (s == 0.0) {
        uint8_t v = clamp_byte(static_cast<int>(l * 255.0));
        return RGB(v, v, v);
    }

    double q = l < 0.5 ? l * (1.0 + s) : l + s - l * s;
    double p = 2.0 * l - q;

    double r = hue_convert(p, q, h + 1.0 / 3.0);
    double g = hue_convert(p, q, h);
    double b = hue_convert(p, q, h - 1.0 / 3.0);

    return RGB(
        clamp_byte(static_cast<int>(r * 255.0)),
        clamp_byte(static_cast<int>(g * 255.0)),
        clamp_byte(static_cast<int>(b * 255.0))
    );
}

HSV rgb_to_hsv(const RGB& color) {
    double r = color.r / 255.0;
    double g = color.g / 255.0;
    double b = color.b / 255.0;

    double mx = std::max({r, g, b});
    double mn = std::min({r, g, b});
    double d = mx - mn;

    double h = 0.0, s = 0.0;
    double v = mx;

    if (mx != 0.0) {
        s = d / mx;
    }

    if (mx != mn) {
        if (mx == r) {
            h = (g - b) / d + (g < b ? 6.0 : 0.0);
        } else if (mx == g) {
            h = (b - r) / d + 2.0;
        } else {
            h = (r - g) / d + 4.0;
        }
        h /= 6.0;
    }

    return HSV(h * 360.0, s, v);
}

RGB hsv_to_rgb(const HSV& color) {
    double h = color.h / 360.0;
    double s = color.s;
    double v = color.v;

    int i = static_cast<int>(h * 6.0);
    double f = h * 6.0 - i;
    double p = v * (1.0 - s);
    double q = v * (1.0 - f * s);
    double t = v * (1.0 - (1.0 - f) * s);

    double r, g, b;

    switch (i % 6) {
        case 0: r = v; g = t; b = p; break;
        case 1: r = q; g = v; b = p; break;
        case 2: r = p; g = v; b = t; break;
        case 3: r = p; g = q; b = v; break;
        case 4: r = t; g = p; b = v; break;
        default: r = v; g = p; b = q; break;
    }

    return RGB(
        clamp_byte(static_cast<int>(r * 255.0)),
        clamp_byte(static_cast<int>(g * 255.0)),
        clamp_byte(static_cast<int>(b * 255.0))
    );
}

RGB interpolate_rgb(const RGB& start, const RGB& end, double factor) {
    if (factor <= 0.0) return start;
    if (factor >= 1.0) return end;

    return RGB(
        clamp_byte(static_cast<int>(start.r + (end.r - start.r) * factor)),
        clamp_byte(static_cast<int>(start.g + (end.g - start.g) * factor)),
        clamp_byte(static_cast<int>(start.b + (end.b - start.b) * factor))
    );
}

std::vector<RGB> make_gradient(const RGB& start, const RGB& end, int steps) {
    std::vector<RGB> result;
    if (steps < 2) {
        result.push_back(start);
        return result;
    }

    for (int i = 0; i < steps; ++i) {
        double factor = static_cast<double>(i) / (steps - 1);
        result.push_back(interpolate_rgb(start, end, factor));
    }

    return result;
}

std::vector<RGB> make_multi_gradient(const std::vector<RGB>& colors, int steps) {
    std::vector<RGB> result;

    if (colors.empty()) return result;
    if (colors.size() == 1) {
        for (int i = 0; i < steps; ++i) result.push_back(colors[0]);
        return result;
    }

    int segments = static_cast<int>(colors.size()) - 1;
    int per_segment = steps / segments;
    int remainder = steps % segments;

    for (int seg = 0; seg < segments; ++seg) {
        int seg_steps = per_segment + (seg < remainder ? 1 : 0);
        for (int i = 0; i < seg_steps; ++i) {
            double factor = seg_steps > 1 ? static_cast<double>(i) / (seg_steps - 1) : 0.0;
            if (seg < segments - 1 && i == seg_steps - 1) continue;
            result.push_back(interpolate_rgb(colors[seg], colors[seg + 1], factor));
        }
    }

    result.push_back(colors.back());

    while (static_cast<int>(result.size()) < steps) {
        result.push_back(colors.back());
    }
    while (static_cast<int>(result.size()) > steps) {
        result.pop_back();
    }

    return result;
}

std::string ansi_fg(const RGB& color) {
    std::ostringstream ss;
    ss << "\033[38;2;"
       << static_cast<int>(color.r) << ";"
       << static_cast<int>(color.g) << ";"
       << static_cast<int>(color.b) << "m";
    return ss.str();
}

std::string ansi_bg(const RGB& color) {
    std::ostringstream ss;
    ss << "\033[48;2;"
       << static_cast<int>(color.r) << ";"
       << static_cast<int>(color.g) << ";"
       << static_cast<int>(color.b) << "m";
    return ss.str();
}

std::string ansi_reset() {
    return "\033[0m";
}

std::string ansi_fg_256(uint8_t code) {
    std::ostringstream ss;
    ss << "\033[38;5;" << static_cast<int>(code) << "m";
    return ss.str();
}

std::string ansi_bg_256(uint8_t code) {
    std::ostringstream ss;
    ss << "\033[48;5;" << static_cast<int>(code) << "m";
    return ss.str();
}

RGB blend_colors(const RGB& a, const RGB& b, double ratio) {
    return interpolate_rgb(a, b, ratio);
}

RGB invert_color(const RGB& color) {
    return RGB(255 - color.r, 255 - color.g, 255 - color.b);
}

double calc_luminance(const RGB& color) {
    double r = color.r / 255.0;
    double g = color.g / 255.0;
    double b = color.b / 255.0;

    r = r <= 0.03928 ? r / 12.92 : std::pow((r + 0.055) / 1.055, 2.4);
    g = g <= 0.03928 ? g / 12.92 : std::pow((g + 0.055) / 1.055, 2.4);
    b = b <= 0.03928 ? b / 12.92 : std::pow((b + 0.055) / 1.055, 2.4);

    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

double color_distance(const RGB& a, const RGB& b) {
    double dr = static_cast<double>(a.r) - b.r;
    double dg = static_cast<double>(a.g) - b.g;
    double db = static_cast<double>(a.b) - b.b;
    return std::sqrt(dr * dr + dg * dg + db * db);
}

RGB shift_hue(const RGB& color, double degrees) {
    HSL hsl = rgb_to_hsl(color);
    hsl.h = std::fmod(hsl.h + degrees, 360.0);
    if (hsl.h < 0.0) hsl.h += 360.0;
    return hsl_to_rgb(hsl);
}

RGB adjust_saturation(const RGB& color, double amount) {
    HSL hsl = rgb_to_hsl(color);
    hsl.s = std::max(0.0, std::min(1.0, hsl.s + amount));
    return hsl_to_rgb(hsl);
}

RGB adjust_lightness(const RGB& color, double amount) {
    HSL hsl = rgb_to_hsl(color);
    hsl.l = std::max(0.0, std::min(1.0, hsl.l + amount));
    return hsl_to_rgb(hsl);
}

}
