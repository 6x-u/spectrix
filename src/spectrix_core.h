#ifndef SPECTRIX_CORE_H
#define SPECTRIX_CORE_H

#include <cstdint>
#include <cmath>
#include <string>
#include <vector>
#include <algorithm>
#include <sstream>
#include <iomanip>

namespace spectrix {

struct RGB {
    uint8_t r;
    uint8_t g;
    uint8_t b;

    RGB() : r(0), g(0), b(0) {}
    RGB(uint8_t r_, uint8_t g_, uint8_t b_) : r(r_), g(g_), b(b_) {}
};

struct HSL {
    double h;
    double s;
    double l;

    HSL() : h(0.0), s(0.0), l(0.0) {}
    HSL(double h_, double s_, double l_) : h(h_), s(s_), l(l_) {}
};

struct HSV {
    double h;
    double s;
    double v;

    HSV() : h(0.0), s(0.0), v(0.0) {}
    HSV(double h_, double s_, double v_) : h(h_), s(s_), v(v_) {}
};

RGB hex_to_rgb(const std::string& hex);
std::string rgb_to_hex(const RGB& color);

HSL rgb_to_hsl(const RGB& color);
RGB hsl_to_rgb(const HSL& color);

HSV rgb_to_hsv(const RGB& color);
RGB hsv_to_rgb(const HSV& color);

RGB interpolate_rgb(const RGB& start, const RGB& end, double factor);
std::vector<RGB> make_gradient(const RGB& start, const RGB& end, int steps);
std::vector<RGB> make_multi_gradient(const std::vector<RGB>& colors, int steps);

std::string ansi_fg(const RGB& color);
std::string ansi_bg(const RGB& color);
std::string ansi_reset();
std::string ansi_fg_256(uint8_t code);
std::string ansi_bg_256(uint8_t code);

RGB blend_colors(const RGB& a, const RGB& b, double ratio);
RGB invert_color(const RGB& color);
double calc_luminance(const RGB& color);
double color_distance(const RGB& a, const RGB& b);

RGB shift_hue(const RGB& color, double degrees);
RGB adjust_saturation(const RGB& color, double amount);
RGB adjust_lightness(const RGB& color, double amount);

uint8_t clamp_byte(int value);

}

#endif
