#include <Python.h>
#include "spectrix_core.h"

static PyObject* py_hex_to_rgb(PyObject* self, PyObject* args) {
    const char* hex;
    if (!PyArg_ParseTuple(args, "s", &hex)) return NULL;

    spectrix::RGB result = spectrix::hex_to_rgb(std::string(hex));
    return Py_BuildValue("(iii)", result.r, result.g, result.b);
}

static PyObject* py_rgb_to_hex(PyObject* self, PyObject* args) {
    int r, g, b;
    if (!PyArg_ParseTuple(args, "iii", &r, &g, &b)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    std::string result = spectrix::rgb_to_hex(color);
    return PyUnicode_FromString(result.c_str());
}

static PyObject* py_rgb_to_hsl(PyObject* self, PyObject* args) {
    int r, g, b;
    if (!PyArg_ParseTuple(args, "iii", &r, &g, &b)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    spectrix::HSL hsl = spectrix::rgb_to_hsl(color);
    return Py_BuildValue("(ddd)", hsl.h, hsl.s, hsl.l);
}

static PyObject* py_hsl_to_rgb(PyObject* self, PyObject* args) {
    double h, s, l;
    if (!PyArg_ParseTuple(args, "ddd", &h, &s, &l)) return NULL;

    spectrix::HSL hsl(h, s, l);
    spectrix::RGB result = spectrix::hsl_to_rgb(hsl);
    return Py_BuildValue("(iii)", result.r, result.g, result.b);
}

static PyObject* py_rgb_to_hsv(PyObject* self, PyObject* args) {
    int r, g, b;
    if (!PyArg_ParseTuple(args, "iii", &r, &g, &b)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    spectrix::HSV hsv = spectrix::rgb_to_hsv(color);
    return Py_BuildValue("(ddd)", hsv.h, hsv.s, hsv.v);
}

static PyObject* py_hsv_to_rgb(PyObject* self, PyObject* args) {
    double h, s, v;
    if (!PyArg_ParseTuple(args, "ddd", &h, &s, &v)) return NULL;

    spectrix::HSV hsv(h, s, v);
    spectrix::RGB result = spectrix::hsv_to_rgb(hsv);
    return Py_BuildValue("(iii)", result.r, result.g, result.b);
}

static PyObject* py_interpolate(PyObject* self, PyObject* args) {
    int r1, g1, b1, r2, g2, b2;
    double factor;
    if (!PyArg_ParseTuple(args, "iiiiiid", &r1, &g1, &b1, &r2, &g2, &b2, &factor))
        return NULL;

    spectrix::RGB start(
        spectrix::clamp_byte(r1),
        spectrix::clamp_byte(g1),
        spectrix::clamp_byte(b1)
    );
    spectrix::RGB end(
        spectrix::clamp_byte(r2),
        spectrix::clamp_byte(g2),
        spectrix::clamp_byte(b2)
    );
    spectrix::RGB result = spectrix::interpolate_rgb(start, end, factor);
    return Py_BuildValue("(iii)", result.r, result.g, result.b);
}

static PyObject* py_gradient(PyObject* self, PyObject* args) {
    int r1, g1, b1, r2, g2, b2, steps;
    if (!PyArg_ParseTuple(args, "iiiiiii", &r1, &g1, &b1, &r2, &g2, &b2, &steps))
        return NULL;

    spectrix::RGB start(
        spectrix::clamp_byte(r1),
        spectrix::clamp_byte(g1),
        spectrix::clamp_byte(b1)
    );
    spectrix::RGB end(
        spectrix::clamp_byte(r2),
        spectrix::clamp_byte(g2),
        spectrix::clamp_byte(b2)
    );
    std::vector<spectrix::RGB> colors = spectrix::make_gradient(start, end, steps);

    PyObject* list = PyList_New(colors.size());
    for (size_t i = 0; i < colors.size(); ++i) {
        PyList_SetItem(list, i, Py_BuildValue("(iii)", colors[i].r, colors[i].g, colors[i].b));
    }
    return list;
}

static PyObject* py_ansi_fg(PyObject* self, PyObject* args) {
    int r, g, b;
    if (!PyArg_ParseTuple(args, "iii", &r, &g, &b)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    std::string result = spectrix::ansi_fg(color);
    return PyUnicode_FromString(result.c_str());
}

static PyObject* py_ansi_bg(PyObject* self, PyObject* args) {
    int r, g, b;
    if (!PyArg_ParseTuple(args, "iii", &r, &g, &b)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    std::string result = spectrix::ansi_bg(color);
    return PyUnicode_FromString(result.c_str());
}

static PyObject* py_luminance(PyObject* self, PyObject* args) {
    int r, g, b;
    if (!PyArg_ParseTuple(args, "iii", &r, &g, &b)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    double result = spectrix::calc_luminance(color);
    return PyFloat_FromDouble(result);
}

static PyObject* py_blend(PyObject* self, PyObject* args) {
    int r1, g1, b1, r2, g2, b2;
    double ratio;
    if (!PyArg_ParseTuple(args, "iiiiiid", &r1, &g1, &b1, &r2, &g2, &b2, &ratio))
        return NULL;

    spectrix::RGB a(
        spectrix::clamp_byte(r1),
        spectrix::clamp_byte(g1),
        spectrix::clamp_byte(b1)
    );
    spectrix::RGB b(
        spectrix::clamp_byte(r2),
        spectrix::clamp_byte(g2),
        spectrix::clamp_byte(b2)
    );
    spectrix::RGB result = spectrix::blend_colors(a, b, ratio);
    return Py_BuildValue("(iii)", result.r, result.g, result.b);
}

static PyObject* py_shift_hue(PyObject* self, PyObject* args) {
    int r, g, b;
    double degrees;
    if (!PyArg_ParseTuple(args, "iiid", &r, &g, &b, &degrees)) return NULL;

    spectrix::RGB color(
        spectrix::clamp_byte(r),
        spectrix::clamp_byte(g),
        spectrix::clamp_byte(b)
    );
    spectrix::RGB result = spectrix::shift_hue(color, degrees);
    return Py_BuildValue("(iii)", result.r, result.g, result.b);
}

static PyMethodDef SpectrixMethods[] = {
    {"hex_to_rgb", py_hex_to_rgb, METH_VARARGS, NULL},
    {"rgb_to_hex", py_rgb_to_hex, METH_VARARGS, NULL},
    {"rgb_to_hsl", py_rgb_to_hsl, METH_VARARGS, NULL},
    {"hsl_to_rgb", py_hsl_to_rgb, METH_VARARGS, NULL},
    {"rgb_to_hsv", py_rgb_to_hsv, METH_VARARGS, NULL},
    {"hsv_to_rgb", py_hsv_to_rgb, METH_VARARGS, NULL},
    {"interpolate", py_interpolate, METH_VARARGS, NULL},
    {"gradient", py_gradient, METH_VARARGS, NULL},
    {"ansi_fg", py_ansi_fg, METH_VARARGS, NULL},
    {"ansi_bg", py_ansi_bg, METH_VARARGS, NULL},
    {"luminance", py_luminance, METH_VARARGS, NULL},
    {"blend", py_blend, METH_VARARGS, NULL},
    {"shift_hue", py_shift_hue, METH_VARARGS, NULL},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef spectrixmodule = {
    PyModuleDef_HEAD_INIT,
    "_spectrix_native",
    NULL,
    -1,
    SpectrixMethods
};

PyMODINIT_FUNC PyInit__spectrix_native(void) {
    return PyModule_Create(&spectrixmodule);
}
