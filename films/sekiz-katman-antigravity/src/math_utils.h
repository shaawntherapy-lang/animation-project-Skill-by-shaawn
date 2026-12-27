#pragma once

#include <algorithm>
#include <cmath>
#include <cstdint>

constexpr float PI = 3.14159265358979323846f;
constexpr float TWO_PI = 6.28318530717958647692f;
constexpr float INV_PI = 0.31830988618379067154f;
constexpr float INF_F = 1e30f;

struct Vec2 {
    float x = 0.0f, y = 0.0f;
    constexpr Vec2() = default;
    constexpr Vec2(float a, float b) : x(a), y(b) {}
    constexpr Vec2 operator+(const Vec2& o) const { return {x + o.x, y + o.y}; }
    constexpr Vec2 operator-(const Vec2& o) const { return {x - o.x, y - o.y}; }
    constexpr Vec2 operator*(float s) const { return {x * s, y * s}; }
    constexpr Vec2 operator*(const Vec2& o) const { return {x * o.x, y * o.y}; }
    constexpr Vec2 operator/(float s) const { return {x / s, y / s}; }
    constexpr Vec2 operator-() const { return {-x, -y}; }
    Vec2& operator+=(const Vec2& o) { x += o.x; y += o.y; return *this; }
};

inline constexpr Vec2 operator*(float s, const Vec2& v) { return {v.x * s, v.y * s}; }
inline float dot(const Vec2& a, const Vec2& b) { return a.x * b.x + a.y * b.y; }
inline float length2(const Vec2& v) { return dot(v, v); }
inline float length(const Vec2& v) { return std::sqrt(std::max(0.0f, dot(v, v))); }
inline Vec2 normalize(const Vec2& v) {
    float l = length(v);
    return l > 1e-8f ? v / l : Vec2(1.0f, 0.0f);
}

struct Vec3 {
    float x = 0.0f, y = 0.0f, z = 0.0f;
    constexpr Vec3() = default;
    constexpr explicit Vec3(float v) : x(v), y(v), z(v) {}
    constexpr Vec3(float a, float b, float c) : x(a), y(b), z(c) {}
    constexpr Vec3 operator+(const Vec3& o) const { return {x + o.x, y + o.y, z + o.z}; }
    constexpr Vec3 operator-(const Vec3& o) const { return {x - o.x, y - o.y, z - o.z}; }
    constexpr Vec3 operator*(const Vec3& o) const { return {x * o.x, y * o.y, z * o.z}; }
    constexpr Vec3 operator*(float s) const { return {x * s, y * s, z * s}; }
    constexpr Vec3 operator/(float s) const { return {x / s, y / s, z / s}; }
    constexpr Vec3 operator-() const { return {-x, -y, -z}; }
    Vec3& operator+=(const Vec3& o) { x += o.x; y += o.y; z += o.z; return *this; }
    Vec3& operator-=(const Vec3& o) { x -= o.x; y -= o.y; z -= o.z; return *this; }
    Vec3& operator*=(float s) { x *= s; y *= s; z *= s; return *this; }
    Vec3& operator*=(const Vec3& o) { x *= o.x; y *= o.y; z *= o.z; return *this; }
    float operator[](int i) const { return i == 0 ? x : (i == 1 ? y : z); }
    float& operator[](int i) { return i == 0 ? x : (i == 1 ? y : z); }
};

inline constexpr Vec3 operator*(float s, const Vec3& v) { return {v.x * s, v.y * s, v.z * s}; }
inline float dot(const Vec3& a, const Vec3& b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
inline Vec3 cross(const Vec3& a, const Vec3& b) {
    return {
        a.y * b.z - a.z * b.y,
        a.z * b.x - a.x * b.z,
        a.x * b.y - a.y * b.x
    };
}
inline float length2(const Vec3& v) { return dot(v, v); }
inline float length(const Vec3& v) { return std::sqrt(std::max(0.0f, dot(v, v))); }
inline Vec3 normalize(const Vec3& v) {
    float l = length(v);
    return l > 1e-8f ? v / l : Vec3(0.0f, 1.0f, 0.0f);
}

inline float clampf(float x, float lo, float hi) { return x < lo ? lo : (x > hi ? hi : x); }
inline float saturate(float x) { return clampf(x, 0.0f, 1.0f); }
inline float lerpf(float a, float b, float t) { return a + (b - a) * t; }
inline Vec3 lerp(const Vec3& a, const Vec3& b, float t) { return a + (b - a) * t; }
inline Vec3 clampVec(const Vec3& v, float lo, float hi) {
    return {clampf(v.x, lo, hi), clampf(v.y, lo, hi), clampf(v.z, lo, hi)};
}
inline Vec3 vmin(const Vec3& a, const Vec3& b) {
    return {std::min(a.x, b.x), std::min(a.y, b.y), std::min(a.z, b.z)};
}
inline Vec3 vmax(const Vec3& a, const Vec3& b) {
    return {std::max(a.x, b.x), std::max(a.y, b.y), std::max(a.z, b.z)};
}
inline float smoothstep(float e0, float e1, float x) {
    float t = saturate((x - e0) / (e1 - e0));
    return t * t * (3.0f - 2.0f * t);
}
inline float smootherstep(float e0, float e1, float x) {
    float t = saturate((x - e0) / (e1 - e0));
    return t * t * t * (t * (t * 6.0f - 15.0f) + 10.0f);
}
inline float fractf(float x) { return x - std::floor(x); }
inline float luma(const Vec3& c) { return 0.2126f * c.x + 0.7152f * c.y + 0.0722f * c.z; }

inline Vec3 reflect(const Vec3& I, const Vec3& N) {
    return I - N * (2.0f * dot(I, N));
}
inline bool refract(const Vec3& I, const Vec3& N, float eta, Vec3& out) {
    float cosI = -dot(N, I);
    float sinT2 = eta * eta * (1.0f - cosI * cosI);
    if (sinT2 > 1.0f) return false;
    float cosT = std::sqrt(std::max(0.0f, 1.0f - sinT2));
    out = I * eta + N * (eta * cosI - cosT);
    return true;
}
inline float fresnelSchlick(float cosTheta, float f0) {
    float x = saturate(1.0f - cosTheta);
    float x2 = x * x;
    return f0 + (1.0f - f0) * (x2 * x2 * x);
}
inline float henyeyGreenstein(float cosTheta, float g) {
    float g2 = g * g;
    float denom = std::max(1e-4f, 1.0f + g2 - 2.0f * g * cosTheta);
    return (1.0f - g2) / (4.0f * PI * denom * std::sqrt(denom));
}

inline float srgbToLinear(float c) {
    return c <= 0.04045f ? c / 12.92f : std::pow((c + 0.055f) / 1.055f, 2.4f);
}
inline float linearToSrgb(float c) {
    c = std::max(0.0f, c);
    return c <= 0.0031308f ? c * 12.92f : 1.055f * std::pow(c, 1.0f / 2.4f) - 0.055f;
}
inline Vec3 srgbToLinear(const Vec3& c) {
    return {srgbToLinear(c.x), srgbToLinear(c.y), srgbToLinear(c.z)};
}
inline Vec3 linearToSrgb(const Vec3& c) {
    return {linearToSrgb(c.x), linearToSrgb(c.y), linearToSrgb(c.z)};
}

struct Mat3 {
    Vec3 c0, c1, c2; // columns
    static Mat3 identity() { return {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}; }
    static Mat3 rotX(float a) {
        float c = std::cos(a), s = std::sin(a);
        return {{1, 0, 0}, {0, c, s}, {0, -s, c}};
    }
    static Mat3 rotY(float a) {
        float c = std::cos(a), s = std::sin(a);
        return {{c, 0, -s}, {0, 1, 0}, {s, 0, c}};
    }
    static Mat3 rotZ(float a) {
        float c = std::cos(a), s = std::sin(a);
        return {{c, s, 0}, {-s, c, 0}, {0, 0, 1}};
    }
    Vec3 mul(const Vec3& v) const { return c0 * v.x + c1 * v.y + c2 * v.z; }
    Vec3 mulT(const Vec3& v) const { return {dot(c0, v), dot(c1, v), dot(c2, v)}; }
    Mat3 operator*(const Mat3& o) const {
        return {mul(o.c0), mul(o.c1), mul(o.c2)};
    }
};

struct Ray {
    Vec3 o, d;
    Ray() = default;
    Ray(const Vec3& origin, const Vec3& dir) : o(origin), d(dir) {}
    Vec3 at(float t) const { return o + d * t; }
};

struct AABB {
    Vec3 mn{INF_F, INF_F, INF_F};
    Vec3 mx{-INF_F, -INF_F, -INF_F};

    void expand(const Vec3& p) {
        mn = vmin(mn, p);
        mx = vmax(mx, p);
    }
    void expand(const AABB& b) {
        mn = vmin(mn, b.mn);
        mx = vmax(mx, b.mx);
    }
    Vec3 center() const { return (mn + mx) * 0.5f; }
    Vec3 extent() const { return mx - mn; }

    inline bool intersect(const Vec3& ro, const Vec3& invD, float tMin, float tMax, float& tHit) const {
        float tx1 = (mn.x - ro.x) * invD.x;
        float tx2 = (mx.x - ro.x) * invD.x;
        float t0 = std::min(tx1, tx2);
        float t1 = std::max(tx1, tx2);

        float ty1 = (mn.y - ro.y) * invD.y;
        float ty2 = (mx.y - ro.y) * invD.y;
        t0 = std::max(t0, std::min(ty1, ty2));
        t1 = std::min(t1, std::max(ty1, ty2));

        float tz1 = (mn.z - ro.z) * invD.z;
        float tz2 = (mx.z - ro.z) * invD.z;
        t0 = std::max(t0, std::min(tz1, tz2));
        t1 = std::min(t1, std::max(tz1, tz2));

        if (t1 >= std::max(t0, tMin) && t0 <= tMax) {
            tHit = std::max(t0, tMin);
            return true;
        }
        return false;
    }
};

// Fast integer hash utilities (PCG-style)
inline uint32_t hashU32(uint32_t x) {
    x ^= x >> 16;
    x *= 0x7feb352du;
    x ^= x >> 15;
    x *= 0x846ca68bu;
    x ^= x >> 16;
    return x;
}
inline float hash11(uint32_t n) {
    return float(hashU32(n) & 0x00FFFFFFu) * (1.0f / 16777216.0f);
}
inline float hash21(int ix, int iy) {
    uint32_t h = uint32_t(ix) * 374761393u + uint32_t(iy) * 668265263u + 1442695041u;
    return hash11(h);
}
inline Vec2 hash22(int ix, int iy) {
    uint32_t h1 = uint32_t(ix) * 374761393u + uint32_t(iy) * 668265263u;
    uint32_t h2 = uint32_t(ix) * 1274126177u + uint32_t(iy) * 2654435761u + 987654321u;
    return {hash11(h1), hash11(h2)};
}
inline float hash31(int ix, int iy, int iz) {
    uint32_t h = uint32_t(ix) * 374761393u + uint32_t(iy) * 668265263u + uint32_t(iz) * 2147483647u;
    return hash11(h);
}

// Interleaved Gradient Noise (high-frequency screen-space blue-noise-like pattern)
inline float ign(int px, int py) {
    float v = 52.9829189f * fractf(0.06711056f * float(px) + 0.00583715f * float(py));
    return fractf(v);
}

// Smooth 2D value noise
inline float valueNoise2(const Vec2& p) {
    int ix = int(std::floor(p.x));
    int iy = int(std::floor(p.y));
    float fx = p.x - float(ix);
    float fy = p.y - float(iy);
    float ux = fx * fx * (3.0f - 2.0f * fx);
    float uy = fy * fy * (3.0f - 2.0f * fy);
    float a = hash21(ix, iy);
    float b = hash21(ix + 1, iy);
    float c = hash21(ix, iy + 1);
    float d = hash21(ix + 1, iy + 1);
    return lerpf(lerpf(a, b, ux), lerpf(c, d, ux), uy);
}

inline float fbm2(Vec2 p, int octaves = 4) {
    float sum = 0.0f;
    float amp = 0.5f;
    for (int i = 0; i < octaves; ++i) {
        sum += amp * valueNoise2(p);
        p = Vec2(p.x * 1.62f - p.y * 1.21f, p.x * 1.21f + p.y * 1.62f) + Vec2(13.7f, 7.3f);
        amp *= 0.5f;
    }
    return sum;
}

inline float ridgedFbm2(Vec2 p, int octaves = 4) {
    float sum = 0.0f;
    float amp = 0.5f;
    for (int i = 0; i < octaves; ++i) {
        float n = valueNoise2(p);
        float r = 1.0f - std::fabs(2.0f * n - 1.0f);
        sum += amp * r * r;
        p = Vec2(p.x * 1.72f - p.y * 1.13f, p.x * 1.13f + p.y * 1.72f) + Vec2(5.1f, 11.9f);
        amp *= 0.5f;
    }
    return sum;
}

inline float valueNoise3(const Vec3& p) {
    int ix = int(std::floor(p.x));
    int iy = int(std::floor(p.y));
    int iz = int(std::floor(p.z));
    float fx = p.x - float(ix);
    float fy = p.y - float(iy);
    float fz = p.z - float(iz);
    float ux = fx * fx * (3.0f - 2.0f * fx);
    float uy = fy * fy * (3.0f - 2.0f * fy);
    float uz = fz * fz * (3.0f - 2.0f * fz);
    float n000 = hash31(ix, iy, iz);
    float n100 = hash31(ix + 1, iy, iz);
    float n010 = hash31(ix, iy + 1, iz);
    float n110 = hash31(ix + 1, iy + 1, iz);
    float n001 = hash31(ix, iy, iz + 1);
    float n101 = hash31(ix + 1, iy, iz + 1);
    float n011 = hash31(ix, iy + 1, iz + 1);
    float n111 = hash31(ix + 1, iy + 1, iz + 1);
    float x00 = lerpf(n000, n100, ux);
    float x10 = lerpf(n010, n110, ux);
    float x01 = lerpf(n001, n101, ux);
    float x11 = lerpf(n011, n111, ux);
    return lerpf(lerpf(x00, x10, uy), lerpf(x01, x11, uy), uz);
}

// Exact Euclidean distance to nearest Voronoi cell border (for crisp mud cracks)
struct VoronoiCrackResult {
    float edgeDist;
    float cellId;
    float centerDist;
};

inline VoronoiCrackResult voronoiCracks(const Vec2& p) {
    // Organic domain warp so mud plates have realistic meandering polygonal fractures
    Vec2 warp(
        fbm2(p * 1.4f + Vec2(2.3f, 5.1f), 3) - 0.5f,
        fbm2(p * 1.4f + Vec2(8.7f, 1.9f), 3) - 0.5f
    );
    Vec2 q = p + warp * 0.24f;

    int ix = int(std::floor(q.x));
    int iy = int(std::floor(q.y));
    Vec2 f(q.x - float(ix), q.y - float(iy));

    int bestOx = 0, bestOy = 0;
    Vec2 bestR(0.0f, 0.0f);
    float md = 8.0f;

    for (int dy = -1; dy <= 1; ++dy) {
        for (int dx = -1; dx <= 1; ++dx) {
            Vec2 o = hash22(ix + dx, iy + dy);
            Vec2 r(float(dx) + o.x - f.x, float(dy) + o.y - f.y);
            float d2 = dot(r, r);
            if (d2 < md) {
                md = d2;
                bestR = r;
                bestOx = dx;
                bestOy = dy;
            }
        }
    }

    float edgeDist = 8.0f;
    for (int dy = -2; dy <= 2; ++dy) {
        for (int dx = -2; dx <= 2; ++dx) {
            int cx = bestOx + dx;
            int cy = bestOy + dy;
            if (cx == bestOx && cy == bestOy) continue;
            Vec2 o = hash22(ix + cx, iy + cy);
            Vec2 r(float(cx) + o.x - f.x, float(cy) + o.y - f.y);
            Vec2 diff = r - bestR;
            float l = length(diff);
            if (l > 1e-5f) {
                float d = dot(0.5f * (bestR + r), diff / l);
                if (d < edgeDist) edgeDist = d;
            }
        }
    }

    float cid = hash21(ix + bestOx, iy + bestOy);
    return {std::max(0.0f, edgeDist), cid, std::sqrt(std::max(0.0f, md))};
}

// Procedural dual-phase FLOW MAP sampler:
// Continuously advects multi-scale water ripple normals & foam along arbitrary 2D flow vectors
// with half-cycle phase blending to eliminate UV stretching artifacts.
struct FlowSample {
    Vec2 grad;   // (dh/du, dh/dv) ripple slope for normal perturbation
    float foam;  // sparkling micro-crest value in [0, 1]
};

inline float rippleHeightRaw(const Vec2& p) {
    float n1 = valueNoise2(p * 3.1f);
    float n2 = valueNoise2(Vec2(p.x * 6.4f + 3.1f, p.y * 6.4f - 2.7f));
    float w = std::sin(p.x * 5.2f + n1 * 2.4f) * std::cos(p.y * 4.8f - n2 * 2.1f);
    return 0.45f * n1 + 0.30f * n2 + 0.25f * (0.5f + 0.5f * w);
}

inline FlowSample sampleFlowMap(const Vec2& uv, const Vec2& flowVel, float time, float cycleSec = 1.6f) {
    float tNorm = time / cycleSec;
    float phase0 = fractf(tNorm);
    float phase1 = fractf(tNorm + 0.5f);
    float blend = std::fabs(2.0f * phase0 - 1.0f);

    Vec2 uv0 = uv - flowVel * phase0;
    Vec2 uv1 = uv - flowVel * phase1 + Vec2(4.71f, 9.13f);

    constexpr float eps = 0.035f;
    float h0 = rippleHeightRaw(uv0);
    float hx0 = rippleHeightRaw(uv0 + Vec2(eps, 0.0f));
    float hy0 = rippleHeightRaw(uv0 + Vec2(0.0f, eps));
    Vec2 g0((hx0 - h0) / eps, (hy0 - h0) / eps);

    float h1 = rippleHeightRaw(uv1);
    float hx1 = rippleHeightRaw(uv1 + Vec2(eps, 0.0f));
    float hy1 = rippleHeightRaw(uv1 + Vec2(0.0f, eps));
    Vec2 g1((hx1 - h1) / eps, (hy1 - h1) / eps);

    Vec2 g = g0 * (1.0f - blend) + g1 * blend;
    float h = lerpf(h0, h1, blend);
    float foam = smoothstep(0.60f, 0.86f, h);
    return {g, foam};
}

// Animated underwater caustic web (procedural interference + Voronoi ridges)
inline float waterCaustics(const Vec2& p, float t) {
    auto layer = [](const Vec2& q, float tm) {
        int ix = int(std::floor(q.x));
        int iy = int(std::floor(q.y));
        Vec2 f(q.x - float(ix), q.y - float(iy));
        float d1 = 8.0f, d2 = 8.0f;
        for (int dy = -1; dy <= 1; ++dy) {
            for (int dx = -1; dx <= 1; ++dx) {
                Vec2 o = hash22(ix + dx, iy + dy);
                Vec2 anim(
                    0.5f + 0.42f * std::sin(tm * 1.7f + TWO_PI * o.x),
                    0.5f + 0.42f * std::cos(tm * 1.5f + TWO_PI * o.y)
                );
                Vec2 r(float(dx) + anim.x - f.x, float(dy) + anim.y - f.y);
                float d = length(r);
                if (d < d1) { d2 = d1; d1 = d; }
                else if (d < d2) { d2 = d; }
            }
        }
        float ridge = 1.0f - smoothstep(0.0f, 0.24f, d2 - d1);
        return ridge * ridge;
    };
    float c1 = layer(p * 1.15f + Vec2(t * 0.14f, -t * 0.09f), t);
    float c2 = layer(Vec2(p.x * 1.48f - p.y * 0.55f, p.x * 0.55f + p.y * 1.48f) - Vec2(t * 0.11f, t * 0.13f), t * 1.15f + 2.1f);
    return saturate(0.62f * c1 + 0.55f * c2);
}

// Orthonormal basis from normal N
inline void makeONB(const Vec3& N, Vec3& T, Vec3& B) {
    Vec3 up = std::fabs(N.y) < 0.99f ? Vec3(0.0f, 1.0f, 0.0f) : Vec3(1.0f, 0.0f, 0.0f);
    T = normalize(cross(up, N));
    B = cross(N, T);
}

inline Vec3 cosineHemisphere(float u1, float u2, const Vec3& N) {
    float r = std::sqrt(std::max(0.0f, u1));
    float phi = TWO_PI * u2;
    float x = r * std::cos(phi);
    float z = r * std::sin(phi);
    float y = std::sqrt(std::max(0.0f, 1.0f - u1));
    Vec3 T, B;
    makeONB(N, T, B);
    return normalize(T * x + N * y + B * z);
}

inline Vec2 sampleDisc(float u1, float u2) {
    float r = std::sqrt(std::max(0.0f, u1));
    float phi = TWO_PI * u2;
    return {r * std::cos(phi), r * std::sin(phi)};
}
