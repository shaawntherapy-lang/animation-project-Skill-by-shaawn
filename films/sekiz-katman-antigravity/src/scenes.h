#pragma once

#include "bottle.h"
#include "bvh.h"
#include "math_utils.h"
#include "particles.h"
#include "post.h"
#include "trees.h"
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>

struct Camera {
    Vec3 pos;
    Vec3 forward;
    Vec3 right;
    Vec3 up;
    float tanHalfFovY = 0.45f;
    float aspect = 1080.0f / 1920.0f;

    static Camera lookAt(const Vec3& eye, const Vec3& target, const Vec3& worldUp,
                         float fovYDeg, int w, int h) {
        Camera c;
        c.pos = eye;
        c.forward = normalize(target - eye);
        c.right = normalize(cross(c.forward, worldUp));
        c.up = cross(c.right, c.forward);
        c.tanHalfFovY = std::tan(fovYDeg * (PI / 360.0f));
        c.aspect = float(w) / float(h);
        return c;
    }

    inline Ray makeRay(float px, float py, int w, int h) const {
        float u = (2.0f * (px / float(w)) - 1.0f) * aspect * tanHalfFovY;
        float v = (1.0f - 2.0f * (py / float(h))) * tanHalfFovY;
        return Ray(pos, normalize(forward + right * u + up * v));
    }
};

enum HitTag : uint8_t {
    TAG_SKY          = 0,
    TAG_TERRAIN      = 1,
    TAG_TREE         = 2,
    TAG_BOTTLE_LABEL = 3,
    TAG_BOTTLE_OTHER = 4,
    TAG_WATER        = 5,
    TAG_PARTICLE     = 6
};

struct PixelSample {
    Vec3 color{0.0f};
    float depth = 120.0f;
    uint8_t tag = TAG_SKY;
};

// Crystal-clear dielectric particle shader (traces REAL scene behind every droplet/bubble/sphere!)
template <typename EnvFn, typename SceneRefractFn>
inline Vec3 shadeParticleHit(
    const BVHHit& hit,
    const Ray& ray,
    const Vec3& lightDir,
    const Vec3& lightCol,
    EnvFn sampleEnv,
    SceneRefractFn sampleBehind
) {
    Vec3 N = hit.normal;
    Vec3 V = -ray.d;
    if (dot(N, V) < 0.0f) N = -N;
    float NoV = saturate(dot(N, V));

    if (hit.matId == PMAT_GLOW_MOTE) {
        float core = std::pow(NoV, 1.35f);
        Vec3 bg = sampleBehind(Ray(hit.pos + ray.d * 0.03f, ray.d));
        // hit.u > 0.5f => warm sunlit golden-cream rebirth mote (Act 1); else crisp aqua bloom mote (Act 2)
        Vec3 moteTint = (hit.u > 0.5f) ? Vec3(1.55f, 1.48f, 1.15f) : Vec3(0.42f, 1.42f, 2.05f);
        Vec3 glow = moteTint * (hit.extra * (0.55f + 1.35f * core));
        return lerp(bg, glow, saturate(0.45f + 0.52f * core));
    }

    if (hit.matId == PMAT_BUBBLE) {
        // Underwater air bubble: crisp bright silver TIR ring + crystal-clear refractive center
        float fresnel = fresnelSchlick(NoV, 0.025f);
        float tirEdge = smoothstep(0.55f, 0.14f, NoV);
        Vec3 R = reflect(ray.d, N);
        Vec3 reflCol = sampleEnv(R);
        Vec3 refrDir;
        Vec3 refrCol;
        if (refract(ray.d, N, 1.333f, refrDir)) {
            refrDir = normalize(refrDir);
            refrCol = sampleBehind(Ray(hit.pos + refrDir * 0.03f, refrDir));
        } else {
            refrCol = reflCol * 1.15f;
        }
        Vec3 H = normalize(lightDir + V);
        float spec = std::pow(saturate(dot(N, H)), 180.0f) * 3.4f;
        Vec3 col = lerp(refrCol * Vec3(0.94f, 0.99f, 1.02f),
                        reflCol * 1.18f + Vec3(0.32f, 0.60f, 0.76f),
                        saturate(fresnel * 0.65f + tirEdge * 0.68f));
        col += lightCol * spec;
        return col;
    }

    // PMAT_WATER_DROPLET or PMAT_HERO_SPHERE: crystal-clear optical water sphere (IOR 1.333)
    float fresnel = fresnelSchlick(NoV, 0.022f);
    Vec3 R = reflect(ray.d, N);
    Vec3 reflCol = sampleEnv(R);

    Vec3 d1;
    Vec3 exitDir = ray.d;
    float chord = 0.2f;
    if (refract(ray.d, N, 1.0f / 1.333f, d1)) {
        d1 = normalize(d1);
        chord = std::max(0.02f, -2.0f * dot(N, d1));
        Vec3 nExit = normalize(N - d1 * (2.0f * dot(N, d1)));
        Vec3 d2;
        if (refract(d1, -nExit, 1.333f, d2)) {
            exitDir = normalize(d2);
        } else {
            exitDir = d1;
        }
    }

    Vec3 refrCol = sampleBehind(Ray(hit.pos + exitDir * 0.05f, exitDir));
    Vec3 waterAbs(std::exp(-0.12f * chord), std::exp(-0.040f * chord), std::exp(-0.014f * chord));
    refrCol *= waterAbs;

    float darkRim = smoothstep(0.52f, 0.14f, NoV) * (1.0f - fresnel);
    refrCol *= (1.0f - darkRim * (hit.matId == PMAT_HERO_SPHERE ? 0.34f : 0.28f));

    float causticCrescent = std::pow(saturate(dot(-N, lightDir) * 0.6f + 0.4f), 4.5f) * (1.0f - NoV * 0.6f);
    refrCol += Vec3(0.45f, 0.80f, 0.98f) * (causticCrescent * (hit.matId == PMAT_HERO_SPHERE ? 0.38f : 0.24f));

    Vec3 H1 = normalize(lightDir + V);
    Vec3 H2 = normalize(normalize(Vec3(0.75f, 0.42f, 0.50f)) + V);
    float spec1 = std::pow(saturate(dot(N, H1)), 210.0f) * (hit.matId == PMAT_HERO_SPHERE ? 4.0f : 3.5f);
    float spec2 = std::pow(saturate(dot(N, H2)), 80.0f) * 0.60f;

    Vec3 col = lerp(refrCol, reflCol * 1.06f + Vec3(0.10f, 0.14f, 0.18f), saturate(fresnel * 1.12f));
    col += lightCol * spec1 + Vec3(0.86f, 0.96f, 1.02f) * spec2;
    return col;
}

// ============================================================================
// ACT 1 (0.0 - 5.9 s): Thirst -> Replenishment -> REBIRTH!
// - Smooth flat-topped cracked mud plates (zero serrated/jagged edges!)
// - ZERO emissive cyan anywhere in Act 1!
// - Real thin transparent shallow water over visible darkened soil & closing cracks + thin specular wet front
// - 6 varied-depth rooted trees inside frame edges (x<330, x>750) bursting lush green 3.2-5.0 s
// - Mossy green flanking banks beside clear shallow pale-blue water with swirling flow-map ripples,
//   warm sun glints, volumetric light shafts, and floating sunlit glowing motes at 5.0 s!
// - Curved outward thin clear splash crown (no dark skirt!) + varied small spray drops
// ============================================================================
struct Act1TerrainGrid {
    static constexpr int N = 512;
    static constexpr float X_MIN = -14.0f;
    static constexpr float X_MAX =  14.0f;
    static constexpr float Z_MIN = -22.0f;
    static constexpr float Z_MAX =   8.0f;

    struct Cell {
        float baseH;
        float crackDepth;
        float plateVar;
        float grain;
        float fineCrack;
    };
    std::vector<Cell> cells;
    bool initialized = false;

    // Gentle valley basin: shallow central stream/pool channel flanked by slightly elevated mossy banks
    // where the 6 trees stand firmly rooted!
    static inline float analyticBaseH(float x, float z) {
        // Meandering shallow central spring channel running from foreground basin back toward horizon
        float chanCenterX = 0.25f * std::sin((z - 1.15f) * 0.35f);
        float distFromChan = std::fabs(x - chanCenterX);
        float bankRise = 0.26f * smoothstep(0.60f, 1.75f, distFromChan);
        float farRise = smoothstep(-5.5f, -24.0f, z) * (0.48f + 0.35f * std::sin(x * 0.14f + 0.5f) * std::cos(z * 0.09f));
        float gentleRoll = (fbm2(Vec2(x * 0.16f + 3.1f, z * 0.16f - 1.7f), 3) - 0.5f) * 0.28f * smoothstep(1.6f, 5.5f, distFromChan);
        return clampf(bankRise + farRise + gentleRoll, -0.08f, 1.85f);
    }

    void init() {
        if (initialized) return;
        cells.resize(size_t(N) * size_t(N));
        std::vector<float> rawCrack(size_t(N) * size_t(N), 0.0f);
        std::vector<float> rawPlate(size_t(N) * size_t(N), 0.0f);

        for (int iz = 0; iz < N; ++iz) {
            float vz = float(iz) / float(N - 1);
            float z = lerpf(Z_MIN, Z_MAX, vz);
            for (int ix = 0; ix < N; ++ix) {
                float vx = float(ix) / float(N - 1);
                float x = lerpf(X_MIN, X_MAX, vx);

                float baseH = analyticBaseH(x, z);

                // 1. Dominant HERO meandering foreground crack leading from bottom foreground -> impact (0, 1.15)
                float heroCurveX = 0.20f * std::sin((z - 1.15f) * 1.10f)
                                 + 0.08f * std::cos((z - 1.15f) * 2.25f + 0.5f)
                                 + 0.04f * (z - 1.15f);
                float heroWarp = (fbm2(Vec2(x * 1.4f, z * 1.4f), 2) - 0.5f) * 0.10f;
                float dHero = std::fabs((x - heroCurveX) + heroWarp);
                float heroMask = smoothstep(0.35f, 1.30f, z) * smoothstep(6.2f, 4.0f, z);
                float heroCrack = (1.0f - smoothstep(0.016f, 0.115f, dHero)) * heroMask;

                // 2. Crisp narrower natural Voronoi fissures with FLAT smooth clay plate tops (NO chunky rock blocks!)
                VoronoiCrackResult v1 = voronoiCracks(Vec2(x * 0.74f, z * 0.74f));
                VoronoiCrackResult v2 = voronoiCracks(Vec2(x * 1.85f + 9.3f, z * 1.85f - 6.1f));

                float widthVar = 0.72f + 0.52f * fbm2(Vec2(x * 0.52f + 4.2f, z * 0.52f - 2.9f), 2);
                float c1Deep = 1.0f - smoothstep(0.010f, 0.052f * widthVar, v1.edgeDist);
                float c1Shoulder = 1.0f - smoothstep(0.024f, 0.092f * widthVar, v1.edgeDist);
                float c2Fine = 1.0f - smoothstep(0.006f, 0.036f, v2.edgeDist);

                float distFade = smoothstep(-19.0f, -4.5f, z);
                float crackDepth = -(0.175f * heroCrack * heroCrack
                                   + 0.145f * c1Deep * c1Deep
                                   + 0.032f * c1Shoulder
                                   + 0.036f * c2Fine * c2Fine) * distFade;

                // Smooth low-frequency flat clay plate height variation (strictly below Nyquist -> ZERO jagged edges!)
                float smoothTilt = (fbm2(Vec2(x * 1.35f + 1.1f, z * 1.35f - 2.2f), 2) - 0.5f) * 0.012f;
                float plateVar = ((v1.cellId - 0.5f) * 0.014f + smoothTilt) * distFade;
                float grain = fbm2(Vec2(x * 3.2f, z * 3.2f), 4);

                size_t idx = size_t(iz) * N + ix;
                rawCrack[idx] = crackDepth;
                rawPlate[idx] = plateVar;
                cells[idx] = {baseH, crackDepth, plateVar, grain, c2Fine * distFade};
            }
        }

        // 1-pass 3x3 Gaussian smooth on crackDepth & plateVar -> guarantees butter-smooth plate silhouettes!
        for (int iz = 1; iz < N - 1; ++iz) {
            for (int ix = 1; ix < N - 1; ++ix) {
                auto sm = [&](const std::vector<float>& src) {
                    size_t c = size_t(iz) * N + ix;
                    return (
                        4.0f * src[c]
                      + 2.0f * (src[c - 1] + src[c + 1] + src[c - N] + src[c + N])
                      + 1.0f * (src[c - N - 1] + src[c - N + 1] + src[c + N - 1] + src[c + N + 1])
                    ) * (1.0f / 16.0f);
                };
                size_t idx = size_t(iz) * N + ix;
                cells[idx].crackDepth = sm(rawCrack);
                cells[idx].plateVar = sm(rawPlate);
            }
        }
        initialized = true;
    }

    inline Cell sampleGrid(float x, float z) const {
        if (x <= X_MIN || x >= X_MAX || z <= Z_MIN || z >= Z_MAX) {
            return {analyticBaseH(x, z), 0.0f, 0.0f, 0.5f, 0.0f};
        }
        float fx = ((x - X_MIN) / (X_MAX - X_MIN)) * float(N - 1);
        float fz = ((z - Z_MIN) / (Z_MAX - Z_MIN)) * float(N - 1);
        fx = clampf(fx, 0.0f, float(N - 1.001f));
        fz = clampf(fz, 0.0f, float(N - 1.001f));
        int x0 = int(fx), z0 = int(fz);
        int x1 = std::min(N - 1, x0 + 1);
        int z1 = std::min(N - 1, z0 + 1);
        float tx = fx - float(x0);
        float tz = fz - float(z0);
        const Cell& a = cells[size_t(z0) * N + x0];
        const Cell& b = cells[size_t(z0) * N + x1];
        const Cell& c = cells[size_t(z1) * N + x0];
        const Cell& d = cells[size_t(z1) * N + x1];
        auto blerp = [&](float va, float vb, float vc, float vd) {
            return lerpf(lerpf(va, vb, tx), lerpf(vc, vd, tx), tz);
        };
        return {
            blerp(a.baseH, b.baseH, c.baseH, d.baseH),
            blerp(a.crackDepth, b.crackDepth, c.crackDepth, d.crackDepth),
            blerp(a.plateVar, b.plateVar, c.plateVar, d.plateVar),
            blerp(a.grain, b.grain, c.grain, d.grain),
            blerp(a.fineCrack, b.fineCrack, c.fineCrack, d.fineCrack)
        };
    }

    // Unified expanding radial hydration front radius
    inline float waveRadius(float t) const {
        if (t <= 2.75f) return -2.0f;
        float u = saturate((t - 2.75f) / 2.65f);
        return 15.5f * (1.0f - std::pow(1.0f - u, 1.90f));
    }

    // Organic soft wet-front mask (seeps organically along cracks & uneven terrain!)
    inline float wetnessAt(float x, float z, float t, float* outFrontEdge = nullptr) const {
        if (t <= 2.75f) {
            if (outFrontEdge) *outFrontEdge = 0.0f;
            return 0.0f;
        }
        float r = length(Vec2(x, z - 1.15f));
        float rw = waveRadius(t);
        float wobble = (fbm2(Vec2(x * 0.75f, z * 0.75f), 2) - 0.5f) * 0.42f;
        float signedD = r - (rw + wobble);
        if (outFrontEdge) {
            // Razor-thin liquid meniscus ridge right along the advancing water edge
            *outFrontEdge = std::exp(-std::pow(signedD / 0.085f, 2.0f));
        }
        return smoothstep(0.32f, -0.78f, signedD);
    }

    // Standing shallow water pool depth (collects cleanly in the central shallow basin, leaving raised mossy green banks!)
    inline float shallowWaterDepth(float x, float z, float t, float wet) const {
        if (wet <= 0.02f) return 0.0f;
        float baseH = analyticBaseH(x, z);
        // Water level sits naturally around y = 0.145 -> fills the central basin & shallow channel,
        // while outer elevated banks (baseH > 0.16) stay lush moist earth & sunlit green moss!
        float poolLevel = 0.155f * smoothstep(2.75f, 3.85f, t);
        float depth = std::max(0.0f, poolLevel - baseH);
        // Thin glistening water sheet right behind advancing front even on gently sloped ground
        float thinSheet = 0.018f * wet * (1.0f - smoothstep(0.24f, 0.42f, baseH));
        return (depth + thinSheet) * wet;
    }

    inline float heightAt(float x, float z, float t, float* outCrackOpen = nullptr,
                          float* outCrackDepth = nullptr, float* outGrain = nullptr,
                          float* outFineCrack = nullptr) const {
        Cell c = sampleGrid(x, z);
        float wet = wetnessAt(x, z, t);
        // Progressive fissure closure: cracks stay visibly filling with water just behind the front,
        // then smoothly heal shut behind it!
        float crackOpen = 1.0f - smootherstep(0.22f, 0.96f, wet);
        if (outCrackOpen) *outCrackOpen = crackOpen;
        if (outCrackDepth) *outCrackDepth = c.crackDepth;
        if (outGrain) *outGrain = c.grain;
        if (outFineCrack) *outFineCrack = c.fineCrack;
        return c.baseH + (c.crackDepth + c.plateVar) * crackOpen;
    }

    Vec3 normalAt(float x, float z, float t, float dist) const {
        float e = clampf(0.032f + 0.008f * dist, 0.032f, 0.20f);
        float hL = heightAt(x - e, z, t);
        float hR = heightAt(x + e, z, t);
        float hD = heightAt(x, z - e, t);
        float hU = heightAt(x, z + e, t);
        return normalize(Vec3(hL - hR, 2.0f * e, hD - hU));
    }

    bool intersect(const Ray& ray, float tMin, float tMax, float tTime, float& outT) const {
        float tEnd = std::min(tMax, 130.0f);
        if (ray.d.y > 0.04f && ray.o.y > 2.1f) return false;

        float t = tMin;
        float prevT = t;
        for (int i = 0; i < 120 && t < tEnd; ++i) {
            Vec3 p = ray.at(t);
            if (p.y > 2.05f && ray.d.y >= 0.0f) return false;
            float h = (p.x > X_MIN && p.x < X_MAX && p.z > Z_MIN && p.z < Z_MAX)
                    ? heightAt(p.x, p.z, tTime)
                    : analyticBaseH(p.x, p.z);
            float diff = p.y - h;
            if (diff <= 0.0f) {
                float lo = prevT, hi = t;
                for (int b = 0; b < 6; ++b) {
                    float mid = 0.5f * (lo + hi);
                    Vec3 mp = ray.at(mid);
                    float mh = (mp.x > X_MIN && mp.x < X_MAX && mp.z > Z_MIN && mp.z < Z_MAX)
                             ? heightAt(mp.x, mp.z, tTime)
                             : analyticBaseH(mp.x, mp.z);
                    if (mp.y - mh <= 0.0f) hi = mid;
                    else lo = mid;
                }
                outT = 0.5f * (lo + hi);
                return true;
            }
            prevT = t;
            float step = std::max(0.026f + 0.011f * t, diff * 0.55f);
            t += step;
        }

        if (ray.d.y < -0.002f) {
            float tPlane = (0.42f - ray.o.y) / ray.d.y;
            if (tPlane > tMin && tPlane < tEnd) {
                outT = tPlane;
                return true;
            }
        }
        return false;
    }

    float computeTerrainGTAO(const Vec3& p, float tTime) const {
        static constexpr float COS6[6] = {1.0f, 0.5f, -0.5f, -1.0f, -0.5f, 0.5f};
        static constexpr float SIN6[6] = {0.0f, 0.866025f, 0.866025f, 0.0f, -0.866025f, -0.866025f};
        float occ = 0.0f;
        for (int i = 0; i < 6; ++i) {
            float maxSlope = 0.0f;
            const float radii[2] = {0.08f, 0.22f};
            for (int r = 0; r < 2; ++r) {
                float rad = radii[r];
                float h = heightAt(p.x + COS6[i] * rad, p.z + SIN6[i] * rad, tTime);
                float slope = (h - p.y) / rad;
                if (slope > maxSlope) maxSlope = slope;
            }
            float sinH = maxSlope / std::sqrt(1.0f + maxSlope * maxSlope);
            occ += saturate(sinH);
        }
        return clampf(1.0f - 0.68f * (occ / 6.0f), 0.20f, 1.0f);
    }

    float shadowHeightfield(const Vec3& p, const Vec3& lDir, float tTime) const {
        float res = 1.0f;
        float t = 0.05f;
        for (int i = 0; i < 18 && t < 6.0f; ++i) {
            Vec3 q = p + lDir * t;
            float h = heightAt(q.x, q.z, tTime);
            float dh = q.y - h;
            if (dh < 0.0f) return 0.0f;
            res = std::min(res, 6.5f * dh / t);
            t += std::max(0.055f, dh * 0.65f + 0.045f * t);
        }
        return saturate(res);
    }
};

// Falling crystal teardrop (< 2.75 s) & CURVED OUTWARD, THIN, CLEAR, SHORT-LIVED splash crown (2.75 .. 3.45 s)!
inline float act1DropAndCrownSDF(const Vec3& p, float t, bool& isCrown) {
    Vec3 impact(0.0f, 0.0f, 1.15f);
    isCrown = false;

    if (t < 2.752f) {
        float dt = std::max(0.0f, 2.75f - t);
        float dropY = 0.19f + 0.5f * 8.2f * dt * dt;
        Vec3 q = p - Vec3(impact.x, dropY, impact.z);
        float rad = 0.25f;
        Vec3 qs(q.x, q.y / 1.32f, q.z);
        float taper = 1.0f - 0.44f * smoothstep(0.0f, rad * 1.08f, qs.y);
        qs.x /= std::max(0.30f, taper);
        qs.z /= std::max(0.30f, taper);
        return (length(qs) - rad) * 0.72f;
    }

    // Short-lived (0.15 s rise, collapses by 0.70 s), GRACEFULLY CURVED OUTWARD, razor-thin rim!
    float dt = t - 2.75f;
    if (dt < 0.0f || dt > 0.72f) return INF_F;
    isCrown = true;

    Vec3 q = p - Vec3(impact.x, 0.005f, impact.z);
    float r = std::sqrt(q.x * q.x + q.z * q.z);
    float ang = std::atan2(q.z, q.x);

    float rise = smoothstep(0.0f, 0.15f, dt);
    float collapse = 1.0f - smootherstep(0.24f, 0.70f, dt);
    float env = rise * collapse;
    if (env <= 0.008f) return INF_F;

    float asymR = 0.90f + 0.15f * std::sin(ang * 2.0f + 0.5f) + 0.10f * std::cos(ang * 5.0f - 1.1f);
    float baseR = (0.15f + 0.52f * std::pow(saturate(dt / 0.70f), 0.72f)) * asymR;
    // Graceful parabolic outward bell curve (NOT straight cone walls!)
    float yClamped = std::max(0.0f, q.y);
    float crownR = baseR + 0.24f * yClamped + 1.35f * yClamped * yClamped;

    float tipProfile = act1IrregularCrownTip(ang);
    float maxH = (0.14f + 0.44f * tipProfile) * env;
    // Paper-thin tapering liquid wall (extra thin at the top rim!)
    float hFrac = saturate(yClamped / std::max(0.08f, maxH));
    float wallThick = lerpf(0.022f, 0.007f, hFrac);

    float dr = std::fabs(r - crownR) - wallThick;
    float dy = std::max(q.y - maxH, -q.y);
    float dCrown = std::max(dr, dy);

    // Subtle delicate beaded lip along curved tips
    float rimR = baseR + 0.24f * maxH + 1.35f * maxH * maxH;
    float dRim = std::sqrt((r - rimR) * (r - rimR) + (q.y - maxH) * (q.y - maxH)) - (0.015f * env * tipProfile);

    // Brief delicate central Worthington rebound jet (0.16 .. 0.62 s)
    float jetEnv = smoothstep(0.16f, 0.30f, dt) * (1.0f - smootherstep(0.38f, 0.64f, dt));
    float dJet = INF_F;
    if (jetEnv > 0.01f) {
        float jetH = 0.48f * jetEnv;
        float jetR = lerpf(0.062f, 0.018f, saturate(yClamped / std::max(0.08f, jetH)));
        float dJ = std::max(r - jetR, std::max(q.y - jetH, -q.y));
        float tipB = length(Vec3(q.x, q.y - jetH, q.z)) - 0.038f * jetEnv;
        dJet = std::min(dJ, tipB);
    }

    return std::min(std::min(dCrown, dRim), dJet) * 0.66f;
}

inline bool intersectAct1Liquid(const Ray& ray, float tMin, float tMax, float tTime,
                                float& outT, Vec3& outN, bool& outIsCrown) {
    if (tTime > 3.48f) return false;
    Vec3 center(0.0f, tTime < 2.752f ? (0.19f + 0.5f * 8.2f * std::max(0.0f, 2.75f - tTime) * std::max(0.0f, 2.75f - tTime)) : 0.34f, 1.15f);
    float boundR = (tTime < 2.752f) ? 0.50f : 1.48f;
    Vec3 oc = ray.o - center;
    float b = dot(oc, ray.d);
    float c = dot(oc, oc) - boundR * boundR;
    float disc = b * b - c;
    if (disc < 0.0f) return false;
    float sd = std::sqrt(disc);
    float t0 = std::max(tMin, -b - sd);
    float t1 = std::min(tMax, -b + sd);
    if (t0 > t1) return false;

    float t = t0;
    bool crown = false;
    for (int i = 0; i < 48 && t < t1; ++i) {
        Vec3 p = ray.at(t);
        float d = act1DropAndCrownSDF(p, tTime, crown);
        if (d < 0.0018f) {
            constexpr float e = 0.0022f;
            bool dummy = false;
            Vec3 n = normalize(Vec3(
                act1DropAndCrownSDF(p + Vec3(e, 0, 0), tTime, dummy) - act1DropAndCrownSDF(p - Vec3(e, 0, 0), tTime, dummy),
                act1DropAndCrownSDF(p + Vec3(0, e, 0), tTime, dummy) - act1DropAndCrownSDF(p - Vec3(0, e, 0), tTime, dummy),
                act1DropAndCrownSDF(p + Vec3(0, 0, e), tTime, dummy) - act1DropAndCrownSDF(p - Vec3(0, 0, e), tTime, dummy)
            ));
            outT = t;
            outN = n;
            outIsCrown = crown;
            return true;
        }
        t += std::max(0.003f, d);
    }
    return false;
}

struct Act1Resources {
    Act1TerrainGrid terrain;
    FractalForest forest;
    bool ready = false;

    void ensureInit() {
        if (ready) return;
        terrain.init();
        buildAct1Forest(forest, [&](float x, float z) {
            float minH = terrain.heightAt(x, z, 0.0f);
            for (int i = 0; i < 4; ++i) {
                float a = float(i) * (PI * 0.5f);
                minH = std::min(minH, terrain.heightAt(x + std::cos(a) * 0.22f, z + std::sin(a) * 0.22f, 0.0f));
            }
            return minH;
        });
        ready = true;
    }
};

struct Act1FrameState {
    float t = 0.0f;
    float coolMix = 0.0f;
    Vec3 sunDir;
    Vec3 sunCol;
    Vec3 skyZenith;
    Vec3 skyHorizon;
    Vec3 fogCol;
    std::vector<float> leafGrowth;
    SceneBVH particles;
    Camera cam;

    void prepare(const Act1Resources& res, float timeSec, int w, int h) {
        t = timeSec;
        coolMix = smootherstep(2.80f, 4.45f, t);

        // Low warm golden upper-left sun -> radiant sunlit morning spring pale-blue daylight!
        sunDir = normalize(lerp(Vec3(-0.64f, 0.30f, -0.71f), Vec3(-0.46f, 0.50f, -0.73f), coolMix));
        sunCol = lerp(Vec3(1.55f, 1.12f, 0.70f), Vec3(1.42f, 1.44f, 1.38f), coolMix);
        skyZenith  = lerp(Vec3(0.68f, 0.56f, 0.44f), Vec3(0.42f, 0.72f, 0.94f), coolMix);
        skyHorizon = lerp(Vec3(0.92f, 0.80f, 0.64f), Vec3(0.80f, 0.92f, 0.98f), coolMix);
        fogCol     = lerp(Vec3(0.88f, 0.75f, 0.59f), Vec3(0.78f, 0.91f, 0.97f), coolMix);

        // Progressive lush leaf unfolding: starts at 3.1 s (near trees first), full across forest at ~4.8 s!
        leafGrowth.resize(res.forest.trees.size());
        for (size_t i = 0; i < res.forest.trees.size(); ++i) {
            float d = res.forest.trees[i].distFromImpact;
            float treeStart = 3.10f + clampf((d - 1.5f) * 0.082f, 0.0f, 0.72f);
            leafGrowth[i] = (t < 3.10f) ? 0.0f : saturate((t - treeStart) / 1.02f);
        }

        buildAct1Particles(particles, t);

        // KEEP dry earth framing! Gentle dolly that keeps all 6 framing trees & roots inside frame edges through 5.9 s!
        float uDolly = smootherstep(0.0f, 3.2f, t);
        float uEnd = smootherstep(3.2f, 5.85f, t);
        Vec3 eye = lerp(Vec3(0.0f, 1.24f, 6.55f), Vec3(0.0f, 1.12f, 5.85f), uDolly);
        eye = lerp(eye, Vec3(0.0f, 1.08f, 5.65f), uEnd);
        Vec3 target = lerp(Vec3(0.0f, 0.30f, 0.0f), Vec3(0.0f, 0.28f, 0.0f), uDolly);
        target = lerp(target, Vec3(0.0f, 0.32f, -0.35f), uEnd); // subtle joyful lift at 5 s to showcase lush green canopy!
        cam = Camera::lookAt(eye, target, Vec3(0.0f, 1.0f, 0.0f), 52.0f, w, h);
    }

    inline Vec3 evalSky(const Vec3& d) const {
        float up = saturate(d.y);
        Vec3 col = lerp(skyHorizon, skyZenith, std::pow(up, 0.56f));
        float sunAmt = saturate(dot(d, sunDir));
        col += sunCol * (0.26f * std::pow(sunAmt, 10.0f) + 1.6f * std::pow(sunAmt, 150.0f));
        if (d.y > 0.05f) {
            Vec2 cuv(d.x / (d.y + 0.30f), d.z / (d.y + 0.30f));
            float cl = smoothstep(0.48f, 0.78f, fbm2(cuv * 0.62f + Vec2(t * 0.012f, 0.0f), 3));
            col = lerp(col, lerp(Vec3(0.97f, 0.89f, 0.78f), Vec3(0.96f, 0.99f, 1.01f), coolMix), cl * 0.22f * smoothstep(0.05f, 0.24f, d.y));
        }
        return col;
    }

    Vec3 shadeTreeHit(const Act1Resources& res, const BVHHit& hit, const Ray& ray, bool doShadows) const {
        Vec3 N = hit.normal;
        Vec3 V = -ray.d;
        float NoL = saturate(dot(N, sunDir));
        float g = leafGrowth[hit.treeId];

        float shadow = 1.0f;
        if (doShadows) {
            if (res.forest.bvh.occluded(Ray(hit.pos + N * 0.015f, sunDir), 0.025f, 8.0f, leafGrowth.data())) {
                shadow = 0.28f;
            }
        }

        Vec3 col;
        if (hit.type == PRIM_CAPSULE) {
            float bark = ridgedFbm2(Vec2(hit.u * 7.0f, hit.v * 3.0f), 3);
            Vec3 dryBark = lerp(Vec3(0.16f, 0.10f, 0.07f), Vec3(0.30f, 0.21f, 0.14f), bark);
            Vec3 wetBark = lerp(Vec3(0.13f, 0.095f, 0.068f), Vec3(0.24f, 0.18f, 0.125f), bark);
            Vec3 albedo = lerp(dryBark, wetBark, g);
            float rootAO = 0.55f + 0.45f * smoothstep(0.0f, 0.42f, hit.v);
            Vec3 amb = lerp(skyHorizon, skyZenith, 0.45f) * 0.30f * rootAO;
            col = albedo * (amb + sunCol * (NoL * shadow * 0.95f));
        } else {
            // Vibrant fresh sunlit spring botanical green leaves (joyful REBIRTH at 3.2 - 5.9 s!)
            float var = hit.extra;
            Vec3 leafCol = lerp(Vec3(0.12f, 0.40f, 0.14f), Vec3(0.32f, 0.62f, 0.24f), var);
            Vec3 veinCol = Vec3(0.50f, 0.76f, 0.32f);
            Vec3 albedo = lerp(leafCol, veinCol, hit.vein * 0.52f);
            // Warm golden-green sunlit subsurface translucency!
            float backLit = std::pow(saturate(dot(-ray.d, -sunDir) * 0.5f + 0.5f), 2.2f) * 0.55f;
            Vec3 amb = lerp(skyHorizon, skyZenith, 0.35f) * 0.36f;
            col = albedo * (amb + sunCol * (NoL * shadow * 0.92f))
                + Vec3(0.46f, 0.72f, 0.24f) * (backLit * (0.45f + 0.55f * shadow) * 0.58f);
            Vec3 H = normalize(sunDir + V);
            col += sunCol * (std::pow(saturate(dot(N, H)), 48.0f) * 0.22f * shadow);
        }

        float fog = 1.0f - std::exp(-std::max(0.0f, hit.t - 4.0f) * 0.036f);
        return lerp(col, fogCol, saturate(fog));
    }

    // Evaluate rich darkened moist earth + mossy grass ground bed (seen THROUGH transparent shallow water!)
    Vec3 evalSoilBedColor(const Act1Resources& res, const Vec3& p, float tHit, float wet, float shadowVis, float ao) const {
        float crackOpen = 1.0f, crackDepth = 0.0f, grain = 0.5f, fineCrack = 0.0f;
        res.terrain.heightAt(p.x, p.z, t, &crackOpen, &crackDepth, &grain, &fineCrack);
        Vec3 N = res.terrain.normalAt(p.x, p.z, t, tHit);

        float inCrack = saturate((-crackDepth * 5.8f + fineCrack * 0.35f) * crackOpen);
        Vec3 dryClay = lerp(Vec3(0.42f, 0.26f, 0.14f), Vec3(0.66f, 0.44f, 0.26f), grain);
        Vec3 dryCol = lerp(dryClay, Vec3(0.075f, 0.038f, 0.022f), inCrack * 0.90f);

        // Real darkened wet earth (physically wet soil is richer, darker, warmer umber — NOT grey!)
        Vec3 darkWetSoil = dryClay * Vec3(0.36f, 0.34f, 0.32f);
        darkWetSoil = lerp(darkWetSoil, Vec3(0.04f, 0.03f, 0.025f), inCrack * 0.85f);

        // Lush fresh spring moss & grass blooming along the moist flanking banks beside the shallow blue pool!
        float chanCenterX = 0.25f * std::sin((p.z - 1.15f) * 0.35f);
        float distFromChan = std::fabs(p.x - chanCenterX);
        float bankMask = smoothstep(0.50f, 1.35f, distFromChan);
        float mossNoise = fbm2(Vec2(p.x * 1.6f + 2.3f, p.z * 1.6f - 1.4f), 3);
        float mossBloom = smootherstep(3.05f, 4.75f, t) * wet * bankMask * smoothstep(0.28f, 0.68f, mossNoise + 0.22f * bankMask);
        Vec3 mossGreen = lerp(Vec3(0.14f, 0.36f, 0.12f), Vec3(0.32f, 0.54f, 0.20f), mossNoise);
        Vec3 wetBed = lerp(darkWetSoil, mossGreen, mossBloom * 0.85f);

        // Clear shallow blue-aqua stream bed turns clearly blue-ish by 3.7 s (no muddy brown 3.3-4.3 s!)
        float streamBed = (1.0f - bankMask) * smootherstep(3.05f, 3.85f, t) * wet;
        wetBed = lerp(wetBed, lerp(Vec3(0.24f, 0.48f, 0.62f), Vec3(0.38f, 0.66f, 0.80f), grain), streamBed * 0.74f);

        Vec3 albedo = lerp(dryCol, wetBed, wet);
        float NoL = saturate(dot(N, sunDir));
        Vec3 amb = lerp(skyHorizon, skyZenith, 0.45f) * 0.32f;
        return albedo * (amb * ao + sunCol * (NoL * shadowVis * 1.05f));
    }

    // Fast real scene tracer behind clear water drops & splash crown
    Vec3 traceBehindWater(const Act1Resources& res, const Ray& r) const {
        float tTerr = INF_F;
        bool hasTerr = res.terrain.intersect(r, 0.02f, 65.0f, t, tTerr);
        BVHHit th;
        bool hasTree = res.forest.bvh.intersect(r, 0.02f, hasTerr ? tTerr : 65.0f, th, leafGrowth.data());
        if (hasTree) return shadeTreeHit(res, th, r, false);
        if (hasTerr) {
            Vec3 bp = r.at(tTerr);
            float bWet = res.terrain.wetnessAt(bp.x, bp.z, t);
            Vec3 bed = evalSoilBedColor(res, bp, tTerr, bWet, 0.90f, 0.85f);
            float fog = 1.0f - std::exp(-std::max(0.0f, tTerr - 4.0f) * 0.036f);
            return lerp(bed, fogCol, saturate(fog));
        }
        return evalSky(r.d);
    }

    Vec3 traceReflection(const Act1Resources& res, const Ray& reflRay) const {
        BVHHit th;
        if (res.forest.bvh.intersect(reflRay, 0.05f, 26.0f, th, leafGrowth.data())) {
            return shadeTreeHit(res, th, reflRay, false);
        }
        return evalSky(reflRay.d);
    }

    PixelSample tracePixel(const Act1Resources& res, const Ray& ray, int px, int py, bool highQuality) const {
        (void)px; (void)py;
        PixelSample out;
        float bestT = 135.0f;

        float tTerr = INF_F;
        bool hitTerr = res.terrain.intersect(ray, 0.02f, bestT, t, tTerr);
        if (hitTerr) bestT = tTerr;

        BVHHit treeHit;
        bool hitTree = res.forest.bvh.intersect(ray, 0.02f, bestT, treeHit, leafGrowth.data());
        if (hitTree) bestT = treeHit.t;

        float tLiq = INF_F;
        Vec3 nLiq;
        bool isCrown = false;
        bool hitLiq = intersectAct1Liquid(ray, 0.02f, bestT, t, tLiq, nLiq, isCrown);
        if (hitLiq) bestT = tLiq;

        BVHHit partHit;
        bool hitPart = particles.intersect(ray, 0.02f, bestT, partHit, nullptr);
        if (hitPart) bestT = partHit.t;

        if (!hitTerr && !hitTree && !hitLiq && !hitPart) {
            out.color = evalSky(ray.d);
            out.depth = 135.0f;
            out.tag = TAG_SKY;
            return out;
        }

        out.depth = bestT;

        if (hitPart) {
            out.tag = TAG_PARTICLE;
            out.color = shadeParticleHit(
                partHit, ray, sunDir, sunCol,
                [&](const Vec3& d) { return evalSky(d); },
                [&](const Ray& br) { return traceBehindWater(res, br); }
            );
            return out;
        }

        // Crystal-clear falling teardrop & curved outward thin splash crown (ZERO dark grey-green skirt!)
        if (hitLiq) {
            out.tag = TAG_WATER;
            Vec3 p = ray.at(tLiq);
            Vec3 V = -ray.d;
            Vec3 N = nLiq;
            if (dot(N, V) < 0.0f) N = -N;
            float NoV = saturate(dot(N, V));
            float fresnel = fresnelSchlick(NoV, 0.024f);

            Vec3 R = reflect(ray.d, N);
            Vec3 reflCol = traceReflection(res, Ray(p + N * 0.02f, R));

            Vec3 refrD;
            Vec3 refrCol;
            if (refract(ray.d, N, 1.0f / 1.333f, refrD)) {
                refrD = normalize(refrD);
                // Thin splash membrane bends lightly (keeps clear view of bright scene behind — NO dark cup!)
                Vec3 exitD = isCrown
                    ? normalize(lerp(ray.d, refrD, 0.22f))
                    : normalize(refrD - N * (0.28f * dot(N, refrD)));
                refrCol = traceBehindWater(res, Ray(p + exitD * 0.10f, exitD));
            } else {
                refrCol = reflCol;
            }

            if (isCrown) {
                // Crystal-clear thin splash sheet: bright translucent sky-tinted liquid, NO dark lower skirt!
                Vec3 clearTint(0.95f, 0.985f, 1.00f);
                refrCol = lerp(refrCol * clearTint, evalSky(ray.d) * 1.04f, 0.24f);
                Vec3 H1 = normalize(sunDir + V);
                Vec3 H2 = normalize(normalize(Vec3(0.62f, 0.58f, 0.52f)) + V);
                float spec1 = std::pow(saturate(dot(N, H1)), 190.0f) * 4.2f;
                float spec2 = std::pow(saturate(dot(N, H2)), 75.0f) * 1.15f;
                // Bright glistening silver-white rim along outward-curved splash edge!
                float rimShine = std::pow(1.0f - NoV, 2.2f) * 0.55f;
                out.color = lerp(refrCol, reflCol * 1.10f + Vec3(0.18f, 0.22f, 0.26f), saturate(fresnel * 1.15f + 0.14f))
                          + sunCol * spec1 + Vec3(0.94f, 0.97f, 1.00f) * (spec2 + rimShine);
            } else {
                // Falling plump crystal water teardrop
                Vec3 absTint(0.92f, 0.97f, 0.995f);
                refrCol *= absTint;
                float darkContrast = smoothstep(0.48f, 0.12f, NoV) * (1.0f - fresnel);
                refrCol *= (1.0f - darkContrast * 0.42f);
                Vec3 H1 = normalize(sunDir + V);
                Vec3 H2 = normalize(normalize(Vec3(0.65f, 0.55f, 0.52f)) + V);
                float spec1 = std::pow(saturate(dot(N, H1)), 220.0f) * 3.8f;
                float spec2 = std::pow(saturate(dot(N, H2)), 90.0f) * 0.85f;
                out.color = lerp(refrCol, reflCol * 1.06f + Vec3(0.10f, 0.14f, 0.18f), saturate(fresnel * 1.15f))
                          + sunCol * spec1 + Vec3(0.92f, 0.96f, 1.00f) * spec2;
            }
            return out;
        }

        if (hitTree) {
            out.tag = TAG_TREE;
            out.color = shadeTreeHit(res, treeHit, ray, highQuality);
            return out;
        }

        // Displaced cracked earth -> real transparent thin water sheet over darkened soil & mossy green banks!
        out.tag = TAG_TERRAIN;
        Vec3 p = ray.at(tTerr);
        float crackOpen = 1.0f, crackDepth = 0.0f, grain = 0.5f, fineCrack = 0.0f;
        res.terrain.heightAt(p.x, p.z, t, &crackOpen, &crackDepth, &grain, &fineCrack);
        Vec3 N = res.terrain.normalAt(p.x, p.z, t, tTerr);

        float frontEdge = 0.0f;
        float wet = res.terrain.wetnessAt(p.x, p.z, t, &frontEdge);
        float waterDepth = res.terrain.shallowWaterDepth(p.x, p.z, t, wet);
        float rw = res.terrain.waveRadius(t);
        float distImp = length(Vec2(p.x, p.z - 1.15f));

        // 1. Noise-free 7-tap area-light SOFT SHADOWS
        float shadowVis = 1.0f;
        if (tTerr < 26.0f) {
            Vec3 T, B;
            makeONB(sunDir, T, B);
            static constexpr float VX[7] = { 0.000f,  0.460f, -0.352f, -0.352f,  0.760f, -0.680f,  0.140f };
            static constexpr float VY[7] = { 0.000f,  0.220f,  0.480f, -0.580f, -0.340f,  0.520f, -0.850f };
            int sSamples = highQuality ? 7 : 1;
            float visAcc = 0.0f;
            for (int s = 0; s < sSamples; ++s) {
                Vec3 lDir = normalize(sunDir + (T * VX[s] + B * VY[s]) * 0.072f);
                bool occ = res.forest.bvh.occluded(Ray(p + N * 0.025f, lDir), 0.03f, 15.0f, leafGrowth.data());
                visAcc += occ ? 0.0f : 1.0f;
            }
            float treeShadow = visAcc / float(sSamples);
            float terrShadow = res.terrain.shadowHeightfield(p + N * 0.025f, sunDir, t);
            shadowVis = std::min(treeShadow, terrShadow);
        }

        // 2. Noise-free Horizon-Based GTAO + root contact shadows
        float gtao = (tTerr < 22.0f) ? res.terrain.computeTerrainGTAO(p, t) : 1.0f;
        float creviceAO = 1.0f - saturate(-crackDepth * crackOpen * 4.4f) * 0.80f;
        float rootContactAO = 1.0f;
        for (const auto& tr : res.forest.trees) {
            float d2 = (p.x - tr.rootPos.x) * (p.x - tr.rootPos.x) + (p.z - tr.rootPos.z) * (p.z - tr.rootPos.z);
            float rad = 0.55f * tr.scale;
            if (d2 < rad * rad * 3.0f) {
                rootContactAO *= lerpf(0.36f, 1.0f, smoothstep(0.10f * rad, 1.65f * rad, std::sqrt(d2)));
            }
        }
        float ao = gtao * creviceAO * rootContactAO;

        // 3. Dry or moist earth & mossy banks beneath the water!
        //    When covered by shallow transparent water, refract lookup slightly to show submerged ground & cracks!
        Vec3 col;
        if (waterDepth > 0.002f) {
            float prefilter = 1.0f / (1.0f + tTerr * tTerr * 0.070f);
            Vec2 radialDir = distImp > 1e-3f ? Vec2(p.x / distImp, (p.z - 1.15f) / distImp) : Vec2(1.0f, 0.0f);
            Vec2 swirlDir(-radialDir.y, radialDir.x);

            // Swirling + radial dual-phase FLOW MAP ripples across the clear shallow water!
            float dtImp = std::max(0.0f, t - 2.75f);
            Vec2 flowVel = radialDir * (0.75f * std::exp(-dtImp * 0.25f) + 0.18f) + swirlDir * 0.42f;
            FlowSample fl = sampleFlowMap(Vec2(p.x, p.z) * 0.65f, flowVel, dtImp, 1.75f);

            float ringWave = std::sin(distImp * 5.5f - dtImp * 8.2f)
                           * std::exp(-std::fabs(distImp - rw * 0.55f) * 0.55f)
                           * std::exp(-dtImp * 0.50f) * 0.032f * prefilter;

            // Physical curved meniscus lip right at advancing wet front (catches natural sunlit specular line!)
            float meniscusTilt = frontEdge * 0.24f * prefilter * (1.0f - smoothstep(4.6f, 5.5f, t));

            Vec3 Nwater = normalize(Vec3(
                -fl.grad.x * 0.030f * prefilter - radialDir.x * (ringWave + meniscusTilt),
                1.0f,
                -fl.grad.y * 0.030f * prefilter - radialDir.y * (ringWave + meniscusTilt)
            ));

            // Refracted submerged soil & closing cracks visible RIGHT THROUGH the transparent water sheet!
            Vec3 pRefr(p.x - Nwater.x * waterDepth * 1.1f, p.y, p.z - Nwater.z * waterDepth * 1.1f);
            Vec3 submergedSoil = evalSoilBedColor(res, pRefr, tTerr, wet, shadowVis, ao);

            // Shallow clear blue-aqua water absorption & crisp blue clarity (clearly blue-ish by 3.7 s!)
            float waterBlue = smootherstep(3.00f, 3.80f, t);
            Vec3 waterTrans(
                std::exp(-waterDepth * lerpf(3.2f, 5.2f, waterBlue)),
                std::exp(-waterDepth * lerpf(1.4f, 1.5f, waterBlue)),
                std::exp(-waterDepth * lerpf(0.8f, 0.5f, waterBlue))
            );
            Vec3 shallowBlueTint = lerp(Vec3(0.22f, 0.50f, 0.66f), Vec3(0.38f, 0.72f, 0.88f), waterBlue);
            Vec3 throughWater = submergedSoil * waterTrans + shallowBlueTint * (Vec3(1.0f) - waterTrans) * (0.55f + 0.45f * shadowVis);
            // Delicate clean aqua lift on shallow stream water by 3.7 s
            throughWater = lerp(throughWater, shallowBlueTint * (0.68f + 0.32f * shadowVis), waterBlue * smoothstep(0.015f, 0.095f, waterDepth) * 0.34f);

            // Physical Schlick FRESNEL planar reflection ONLY (NO opaque grey mirror floor hack!)
            Vec3 V = -ray.d;
            float NoV = saturate(dot(Nwater, V));
            float fresnel = fresnelSchlick(NoV, 0.022f);
            Vec3 R = reflect(ray.d, Nwater);
            if (R.y < 0.015f) R.y = 0.015f;
            Vec3 reflCol = traceReflection(res, Ray(p + Vec3(0.0f, 0.03f, 0.0f), normalize(R)));
            reflCol = lerp(reflCol, evalSky(normalize(R)), smoothstep(6.5f, 18.0f, tTerr) * 0.65f);

            // Blend smoothly by water coverage & physical Fresnel angle (grazing -> crisp mirror; looking down -> clear ground!)
            float waterCov = smoothstep(0.002f, 0.032f, waterDepth);
            col = lerp(throughWater, reflCol * Vec3(0.95f, 0.99f, 1.02f), saturate(fresnel * 1.18f * waterCov));

            // Warm sunlit water glints + razor-thin natural specular line at advancing wet front (ZERO emissive cyan!)
            Vec3 H = normalize(sunDir + V);
            float sunGlint = std::pow(saturate(dot(Nwater, H)), 140.0f) * 2.4f * shadowVis * waterCov;
            float sparkleGlint = std::pow(saturate(dot(Nwater, normalize(sunDir + V + Vec3(0.0f, 0.14f, 0.0f)))), 220.0f)
                               * (0.5f + 0.8f * fl.foam) * 1.8f * shadowVis * waterCov;
            // Subtle crisp specular wet-edge meniscus highlight (warm sunlit white, NOT cyan paint!)
            float frontSpec = frontEdge * (0.38f + 0.45f * fresnel) * (1.0f - smoothstep(4.5f, 5.5f, t)) * (0.45f + 0.55f * shadowVis);
            col += sunCol * (sunGlint + sparkleGlint) + lerp(sunCol, Vec3(1.0f, 0.98f, 0.95f), 0.5f) * frontSpec;
        } else {
            // Dry cracked earth or moist elevated green mossy bank (subtle damp sheen where wet > 0!)
            col = evalSoilBedColor(res, p, tTerr, wet, shadowVis, ao);
            if (wet > 0.02f) {
                Vec3 V = -ray.d;
                Vec3 H = normalize(sunDir + V);
                float dampSpec = std::pow(saturate(dot(N, H)), 48.0f) * 0.32f * wet * shadowVis;
                col += sunCol * dampSpec;
            }
        }

        float fog = 1.0f - std::exp(-std::max(0.0f, tTerr - 4.5f) * 0.038f);
        out.color = lerp(col, fogCol, saturate(fog));
        return out;
    }

    // Sunlit volumetric light shafts streaming dramatically through the blooming green canopies!
    Vec3 traceVolumetric(const Act1Resources& res, const Ray& ray, float maxDist, float jitter) const {
        float dist = std::min(maxDist, 18.0f);
        constexpr int STEPS = 14;
        float stepLen = dist / float(STEPS);
        float phase = 0.08f + 0.65f * henyeyGreenstein(dot(ray.d, sunDir), 0.62f);
        Vec3 scatterCol = lerp(Vec3(1.15f, 0.82f, 0.50f), Vec3(1.05f, 1.12f, 0.98f), coolMix);
        // Brighter magical morning light shafts during the 3.4 - 5.9 s Rebirth payoff!
        float rebirthBoost = lerpf(0.75f, 1.65f, smootherstep(3.2f, 4.9f, t));

        Vec3 acc(0.0f);
        for (int i = 0; i < STEPS; ++i) {
            float s = (float(i) + jitter) * stepLen;
            Vec3 p = ray.at(s);
            if (p.y < 0.0f || p.y > 5.2f) continue;
            float hFall = std::exp(-std::max(0.0f, p.y - 0.5f) * 0.36f);
            bool inShadow = res.forest.bvh.occluded(Ray(p, sunDir), 0.05f, 12.0f, leafGrowth.data());
            float vis = inShadow ? 0.04f : 1.0f;
            acc += scatterCol * (vis * phase * hFall * 0.011f * rebirthBoost * stepLen);
        }
        return acc;
    }
};

// ============================================================================
// ACT 2 (5.9 - 12.7 s): Eight Layers
// - KEEP exact layout (stack x=435, hero drop y=900, right-hand counter, bottom Hiyalüronik Asit)
// - More liquid wavy discs with organic curved meniscus rims & subtle surface ripples
// - Brighter luminous active rim + decisive expanding ring wave refracting discs beneath
// - Passed discs smoothly dimmed so the active pierced layer + hero drop command focus
// - More glowing motes with soft bloom
// ============================================================================
struct Act2FrameState {
    float t = 6.0f;
    float discY[8];
    float discHitTime[8];
    float dropY = 0.0f;
    float dropSquish = 1.0f;
    Vec3 keyLightDir;
    Vec3 rimLightDir;
    SceneBVH particles;
    Camera cam;

    static constexpr float DISC_RADIUS = 0.936f;
    static constexpr float DISC_HALF_H = 0.024f;
    static constexpr float DISC_SPACING = 0.54f;
    static constexpr float DROP_RADIUS = 0.185f;

    void prepare(float timeSec, int w, int h) {
        t = timeSec;
        for (int i = 0; i < 8; ++i) {
            discY[i] = -float(i) * DISC_SPACING;
            discHitTime[i] = 6.65f + 0.68f * float(i);
        }

        if (t <= discHitTime[7]) {
            float phase = (t - 6.65f) / 0.68f;
            dropY = -phase * DISC_SPACING - 0.032f * std::sin(TWO_PI * phase);
        } else {
            float dtEnd = t - discHitTime[7];
            float v0 = (DISC_SPACING + 0.032f * TWO_PI) / 0.68f;
            dropY = discY[7] - v0 * (1.0f - std::exp(-2.4f * dtEnd)) / 2.4f;
        }

        dropSquish = 1.0f;
        for (int i = 0; i < 8; ++i) {
            float dt = t - discHitTime[i];
            if (dt > 0.0f && dt < 0.60f) {
                dropSquish += 0.16f * std::exp(-dt * 6.2f) * std::cos(dt * 21.0f);
            }
        }

        keyLightDir = normalize(Vec3(-0.62f, 0.72f, 0.31f));
        rimLightDir = normalize(Vec3(0.68f, 0.35f, -0.64f));

        buildAct2Particles(particles, t, discY, dropY);

        // KEEP exact Act 2 composition (x=435 stack, y=900 drop); slight 10.5 deg pitch keeps all lower gaps crisp!
        float parallaxX = 0.30f * std::sin((t - 5.9f) * 0.45f);
        float camDist = 9.50f;
        float pitchRad = 10.5f * (PI / 180.0f);
        Vec3 target(0.298f, dropY - 0.170f, 0.0f);
        Vec3 eye(
            target.x + parallaxX,
            target.y + camDist * std::sin(pitchRad),
            camDist * std::cos(pitchRad)
        );
        cam = Camera::lookAt(eye, target, Vec3(0.0f, 1.0f, 0.0f), 32.0f, w, h);
    }

    inline Vec3 evalBackground(const Vec3& dir) const {
        float up = clampf(dir.y * 1.4f + 0.52f, 0.0f, 1.0f);
        Vec3 lowTint(0.76f, 0.89f, 0.96f);
        Vec3 midBg  (0.87f, 0.945f, 0.985f);
        Vec3 topBg  (0.93f, 0.97f, 0.995f);
        Vec3 col = (up < 0.5f) ? lerp(lowTint, midBg, up * 2.0f) : lerp(midBg, topBg, (up - 0.5f) * 2.0f);
        float softbox = std::pow(saturate(dot(dir, keyLightDir) * 0.5f + 0.5f), 4.0f);
        col += Vec3(0.045f, 0.045f, 0.045f) * softbox;
        return col;
    }

    bool intersectDrop(const Ray& ray, float tMin, float tMax, float& outT, Vec3& outN) const {
        Vec3 c(0.0f, dropY, 0.0f);
        float rx = DROP_RADIUS / std::sqrt(std::max(0.65f, dropSquish));
        float ry = DROP_RADIUS * 1.08f * dropSquish;
        Vec3 invR(1.0f / rx, 1.0f / ry, 1.0f / rx);
        Vec3 ro = (ray.o - c) * invR;
        Vec3 rd = ray.d * invR;
        float a = dot(rd, rd);
        float b = dot(ro, rd);
        float cc = dot(ro, ro) - 1.0f;
        float disc = b * b - a * cc;
        if (disc < 0.0f) return false;
        float tHit = (-b - std::sqrt(disc)) / a;
        if (tHit < tMin || tHit > tMax) return false;
        outT = tHit;
        Vec3 p = ray.at(tHit) - c;
        outN = normalize(Vec3(p.x / (rx * rx), p.y / (ry * ry), p.z / (rx * rx)));
        return true;
    }

    // COMPLETE closed liquid ellipses for ALL 8 discs (restored from shots3 + organic liquid surface waves,
    // continuous #7CCBEF rim, faint blue transparent centre, bright active bloom + ring wave, passed discs dimmed to ~50%!)
    Vec3 traceStackOnly(const Ray& ray, float tMin, float& outFirstT, uint8_t& outFirstTag) const {
        struct DiscSpan { int idx; float tEnter; };
        DiscSpan hits[8];
        int hitCount = 0;

        for (int i = 0; i < 8; ++i) {
            float t0 = 0.0f, t1 = 0.0f;
            if (intersectAxisCylinderInterval(ray, DISC_RADIUS, discY[i] - DISC_HALF_H, discY[i] + DISC_HALF_H, t0, t1)) {
                if (t1 > tMin && t0 < 22.0f) {
                    hits[hitCount++] = {i, std::max(tMin, t0)};
                }
            }
        }
        for (int i = 1; i < hitCount; ++i) {
            DiscSpan key = hits[i];
            int j = i - 1;
            while (j >= 0 && hits[j].tEnter > key.tEnter) {
                hits[j + 1] = hits[j];
                --j;
            }
            hits[j + 1] = key;
        }

        Vec3 accum(0.0f);
        float trans = 1.0f;
        Vec3 refrDir = ray.d;

        for (int k = 0; k < hitCount && trans > 0.02f; ++k) {
            const DiscSpan& ds = hits[k];
            if (ds.tEnter < outFirstT) { outFirstT = ds.tEnter; outFirstTag = TAG_WATER; }

            Vec3 p = ray.at(ds.tEnter);
            int idx = ds.idx;
            float r = std::sqrt(p.x * p.x + p.z * p.z);
            float rNorm = saturate(r / DISC_RADIUS);
            float ang = std::atan2(p.z, p.x);

            bool isRimEdge = (r > DISC_RADIUS - 0.032f);
            float edgeCurve = smoothstep(0.84f, 1.0f, rNorm);
            Vec3 radial3 = r > 1e-4f ? Vec3(p.x / r, 0.0f, p.z / r) : Vec3(1.0f, 0.0f, 0.0f);
            Vec3 N = isRimEdge
                ? normalize(radial3 * 0.85f + Vec3(0.0f, (p.y >= discY[idx]) ? 0.52f : -0.52f, 0.0f))
                : normalize(Vec3(0.0f, (p.y >= discY[idx]) ? 1.0f : -1.0f, 0.0f) + radial3 * (edgeCurve * 0.45f));

            // Gentle living liquid surface wave + dual-phase swirling FLOW MAP (NEVER discards pixels!)
            Vec2 radial2 = r > 1e-3f ? Vec2(p.x / r, p.z / r) : Vec2(1.0f, 0.0f);
            Vec2 tang2(-radial2.y, radial2.x);
            FlowSample fl = sampleFlowMap(Vec2(p.x, p.z) * 1.50f + Vec2(float(idx) * 1.9f, 0.0f),
                                          radial2 * 0.55f + tang2 * 0.52f, t - 5.9f, 1.50f);
            float waveSlope = 0.075f * std::cos(r * 9.0f - t * 3.0f + float(idx) * 1.7f)
                            + 0.045f * std::cos(ang * 3.0f + t * 2.2f + float(idx));

            float age = t - discHitTime[idx];
            float ringWaveN = 0.0f;
            float ringPulse = 0.0f;
            float activeBoost = 0.0f;
            float rimStrength = 1.0f; // 1.0 = unpassed/upcoming readable discs; active = brighter; passed = ~55% (never invisible!)

            if (age >= 0.0f) {
                float waveR = 0.08f + age * 1.48f;
                float dr = r - waveR;
                float ringEnv = std::exp(-dr * dr * 48.0f) * std::exp(-age * 1.30f);
                ringWaveN = std::sin(dr * 38.0f) * ringEnv * 0.45f;
                ringPulse = ringEnv;
                activeBoost = smoothstep(0.0f, 0.08f, age) * std::exp(-age * 1.45f);
                // Passed discs dim cleanly to ~52% (still clearly complete, readable closed ellipses!)
                rimStrength = lerpf(1.15f, 0.54f, smoothstep(0.55f, 1.25f, age));
            }

            if (!isRimEdge) {
                N = normalize(N + Vec3(
                    -fl.grad.x * 0.080f - radial2.x * (waveSlope + ringWaveN),
                    0.0f,
                    -fl.grad.y * 0.080f - radial2.y * (waveSlope + ringWaveN)
                ));
            }
            Vec3 V = -ray.d;
            if (dot(N, V) < 0.0f) N = -N;
            float NoV = saturate(dot(N, V));
            float fresnel = fresnelSchlick(NoV, 0.032f);

            // Continuous strong liquid meniscus rim around EVERY complete closed ellipse (~#7CCBEF against pale background!)
            float meniscusRim = saturate(smoothstep(0.83f, 0.985f, rNorm) + (isRimEdge ? 0.85f : 0.0f));
            // Linear #7CCBEF is approx (0.20, 0.60, 0.86); deeper meniscus contour (0.14, 0.50, 0.76) reads super cleanly!
            Vec3 centerTint(0.36f, 0.72f, 0.90f);
            Vec3 rimTint(0.15f, 0.54f, 0.80f);
            Vec3 baseCol = lerp(centerTint, rimTint, meniscusRim * 0.85f);

            Vec3 Hkey = normalize(keyLightDir + V);
            Vec3 Hrim = normalize(rimLightDir + V);
            float specWhite = std::pow(saturate(dot(N, Hkey)), 130.0f) * (1.25f + 1.15f * activeBoost);
            float specRim = std::pow(saturate(dot(N, Hrim)), 48.0f) * (0.55f * rimStrength);

            // Active disc: brightest luminous rim with bloom + ONE sharp expanding ring wave!
            Vec3 emissive(0.0f);
            if (age >= 0.0f) {
                Vec3 ringGlowCol(0.55f, 2.30f, 3.20f);
                Vec3 activeRimCol(0.36f, 1.70f, 2.50f);
                emissive = ringGlowCol * (ringPulse * 1.55f)
                         + activeRimCol * (meniscusRim * activeBoost * 1.50f)
                         + Vec3(0.22f, 0.88f, 1.28f) * (activeBoost * 0.22f * (0.4f + 0.6f * fl.foam));
            }

            // Continuous visible opacity across all 8 discs: faint blue centre (~0.10), crisp solid rim (~0.52),
            // dimmed smoothly to ~52% on passed discs, brightest on active!
            float quietOp = (0.095f + 0.20f * fresnel + 0.44f * meniscusRim) * rimStrength;
            float opacity = saturate(quietOp + 0.26f * activeBoost * meniscusRim + 0.46f * ringPulse);
            Vec3 discCol = baseCol + Vec3(1.0f, 1.0f, 1.0f) * specWhite + Vec3(0.50f, 0.84f, 0.98f) * specRim + emissive;

            refrDir = normalize(refrDir + Vec3(N.x, 0.0f, N.z) * (0.020f + 0.048f * std::fabs(ringWaveN)));
            accum += discCol * (opacity * trans);
            trans *= (1.0f - opacity * 0.72f);
        }

        accum += evalBackground(refrDir) * trans;
        return accum;
    }

    PixelSample tracePixel(const Ray& ray, int px, int py) const {
        (void)px; (void)py;
        PixelSample out;

        float tDrop = INF_F;
        Vec3 nDrop;
        bool hasDrop = intersectDrop(ray, 0.05f, 22.0f, tDrop, nDrop);

        BVHHit pHit;
        bool hasPart = particles.intersect(ray, 0.05f, hasDrop ? tDrop : 22.0f, pHit, nullptr);

        float frontLimit = hasDrop ? tDrop : 22.0f;
        if (hasPart && pHit.t < frontLimit) frontLimit = pHit.t;

        float firstT = 22.0f;
        uint8_t firstTag = TAG_SKY;

        if (!hasDrop && !hasPart) {
            out.color = traceStackOnly(ray, 0.05f, firstT, firstTag);
            out.depth = firstT;
            out.tag = firstTag;
            return out;
        }

        // Subtle front-disc veil if drop passes behind front lip of a disc
        Vec3 frontOverlay(0.0f);
        float frontTrans = 1.0f;
        for (int i = 0; i < 8; ++i) {
            float t0 = 0.0f, t1 = 0.0f;
            if (intersectAxisCylinderInterval(ray, DISC_RADIUS, discY[i] - DISC_HALF_H, discY[i] + DISC_HALF_H, t0, t1)) {
                if (t0 > 0.05f && t0 < frontLimit) {
                    float age = t - discHitTime[i];
                    float lit = (age >= 0.0f) ? smoothstep(0.0f, 0.10f, age) * std::exp(-age * 1.5f) : 0.0f;
                    float op = 0.06f + 0.09f * lit;
                    frontOverlay += (Vec3(0.45f, 0.80f, 0.94f) + Vec3(0.32f, 1.55f, 2.25f) * lit) * (op * frontTrans);
                    frontTrans *= (1.0f - op);
                }
            }
        }

        Vec3 heroCol;
        if (hasPart) {
            firstT = pHit.t;
            firstTag = TAG_PARTICLE;
            heroCol = shadeParticleHit(
                pHit, ray, keyLightDir, Vec3(1.50f, 1.52f, 1.56f),
                [&](const Vec3& d) { return evalBackground(d); },
                [&](const Ray& br) {
                    float dtDummy = 22.0f; uint8_t tgDummy = TAG_SKY;
                    return traceStackOnly(br, 0.04f, dtDummy, tgDummy);
                }
            );
        } else {
            // HERO GLASSY BLUE WATER DROP at (435, 900) — high-contrast crystal focal point!
            firstT = tDrop;
            firstTag = TAG_WATER;
            Vec3 p = ray.at(tDrop);
            Vec3 V = -ray.d;
            Vec3 N = nDrop;
            if (dot(N, V) < 0.0f) N = -N;
            float NoV = saturate(dot(N, V));
            float fresnel = fresnelSchlick(NoV, 0.032f);

            Vec3 d1;
            Vec3 exitD = ray.d;
            if (refract(ray.d, N, 1.0f / 1.35f, d1)) {
                d1 = normalize(d1);
                Vec3 nExit = normalize(N - d1 * (2.0f * dot(N, d1)));
                Vec3 d2;
                if (refract(d1, -nExit, 1.35f, d2)) exitD = normalize(d2);
                else exitD = d1;
            }
            float dtDummy = 22.0f; uint8_t tgDummy = TAG_SKY;
            Vec3 refrBg = traceStackOnly(Ray(p + exitD * 0.22f, exitD), 0.05f, dtDummy, tgDummy);

            Vec3 dropGlassTint(0.52f, 0.83f, 0.98f);
            Vec3 darkRimCol(0.05f, 0.26f, 0.46f);
            float rimContrast = smoothstep(0.68f, 0.12f, NoV);
            Vec3 bodyCol = lerp(refrBg * dropGlassTint, darkRimCol, rimContrast * 0.78f);

            float causticSpot = std::pow(saturate(dot(-N, keyLightDir) * 0.55f + 0.45f), 3.0f) * smoothstep(0.10f, 0.65f, NoV);
            bodyCol += Vec3(0.34f, 0.88f, 1.16f) * (causticSpot * 0.72f);

            Vec3 Hkey = normalize(keyLightDir + V);
            Vec3 Hrim = normalize(rimLightDir + V);
            float specCore = std::pow(saturate(dot(N, Hkey)), 240.0f) * 4.8f;
            float specHalo = std::pow(saturate(dot(N, Hkey)), 36.0f) * 0.48f;
            float rightRim = std::pow(saturate(dot(N, Hrim)), 16.0f) * (1.0f - NoV) * 1.55f;

            Vec3 reflCol = evalBackground(reflect(ray.d, N));
            heroCol = lerp(bodyCol, reflCol, saturate(fresnel * 0.70f))
                    + Vec3(1.0f, 1.0f, 1.0f) * (specCore + specHalo)
                    + Vec3(0.55f, 0.88f, 1.00f) * rightRim;
        }

        out.color = frontOverlay + heroCol * frontTrans;
        out.depth = firstT;
        out.tag = firstTag;
        return out;
    }

    Vec3 traceVolumetric(const Ray& ray, float maxDist, float jitter) const {
        float dist = std::min(maxDist, 14.0f);
        constexpr int STEPS = 10;
        float stepLen = dist / float(STEPS);
        float phase = 0.08f + 0.45f * henyeyGreenstein(dot(ray.d, keyLightDir), 0.48f);
        Vec3 acc(0.0f);
        for (int i = 0; i < STEPS; ++i) {
            float s = (float(i) + jitter) * stepLen;
            Vec3 p = ray.at(s);
            float shaft = std::pow(0.5f + 0.5f * std::sin(p.x * 1.6f + p.y * 0.85f + t * 0.35f), 4.0f);
            float env = std::exp(-(p.x * p.x + p.z * p.z) * 0.14f);
            acc += Vec3(0.45f, 0.82f, 0.98f) * (shaft * env * phase * 0.014f * stepLen);
        }
        return acc;
    }
};

// ============================================================================
// ACT 3 (12.7 - 18.3 s): Immersion
// - KEEP exact waterline height & half-submerged floating bottle at 15-18 s!
// - Strictly monotonic small smooth underwater horizontal refraction (ZERO doubled/torn label!)
// - Bright high-contrast curving splash wings & rich fine sparkling droplets (13.55 - 14.35 s)
// - CLEARLY VISIBLE diagonal underwater volumetric sunlight shafts!
// ============================================================================
struct Act3FrameState {
    float t = 13.0f;
    float bottleBaseY = 0.0f;
    BottleTransform bottleXf;
    SceneBVH particles;
    Vec3 sunDir;
    Vec3 shaftDir; // forward-angled diagonal underwater shaft direction so god-rays shine vividly!
    Vec3 sunCol;
    Camera cam;

    static constexpr float BOTTLE_SCALE = 0.68f;

    inline float waterHeight(float x, float z) const {
        float r = std::sqrt(x * x + z * z);
        float h = 0.020f * std::sin(x * 1.55f + t * 1.45f) * std::cos(z * 1.05f - t * 0.90f)
                + 0.010f * std::sin((x * 0.8f - z * 0.7f) * 2.4f + t * 2.0f);
        float dt = t - 13.55f;
        if (dt > 0.0f) {
            float waveFront = dt * 3.0f;
            float ringEnv = std::exp(-std::pow((r - waveFront * 0.55f) / (0.60f + 0.45f * dt), 2.0f));
            float decay = std::exp(-dt * 0.58f) * std::exp(-r * 0.22f);
            h += 0.12f * std::sin(r * 5.4f - dt * 12.5f) * ringEnv * decay;
        }
        return h;
    }

    inline float splitWaveAtX(float xWorld) const {
        float dt = t - 13.55f;
        float base = 0.016f * std::sin(xWorld * 2.1f + t * 1.55f)
                   + 0.008f * std::cos(xWorld * 3.8f - t * 2.2f);
        if (dt > 0.0f) {
            float r = std::fabs(xWorld);
            float ring = std::exp(-std::pow((r - dt * 1.55f) / (0.50f + 0.35f * dt), 2.0f));
            base += 0.048f * std::sin(r * 6.5f - dt * 13.0f) * ring * std::exp(-dt * 0.65f);
        }
        return base;
    }

    Vec3 waterNormal(float x, float z) const {
        constexpr float e = 0.04f;
        float hL = waterHeight(x - e, z);
        float hR = waterHeight(x + e, z);
        float hD = waterHeight(x, z - e);
        float hU = waterHeight(x, z + e);
        float r = std::sqrt(x * x + z * z);
        Vec2 flow = (t > 13.55f && r > 0.05f)
            ? Vec2(x / r, z / r) * (0.85f * std::exp(-(t - 13.55f) * 0.35f)) + Vec2(0.22f, 0.10f)
            : Vec2(0.28f, 0.14f);
        FlowSample fl = sampleFlowMap(Vec2(x, z) * 0.72f, flow, t - 12.7f, 1.65f);
        return normalize(Vec3(
            (hL - hR) / (2.0f * e) - fl.grad.x * 0.040f,
            1.0f,
            (hD - hU) / (2.0f * e) - fl.grad.y * 0.040f
        ));
    }

    // Sweeping outward-curved irregular splash wings (0.15 s rise, collapses by 0.78 s),
    // clearly visible at sides with bright sparkling rims while keeping front bottle crystal readable!
    float splashWingsSDF(const Vec3& p) const {
        float dt = t - 13.55f;
        if (dt < 0.0f || dt > 0.80f || p.y < -0.02f || p.y > 2.3f) return INF_F;
        float rise = smoothstep(0.0f, 0.15f, dt);
        float collapse = 1.0f - smootherstep(0.28f, 0.78f, dt);
        float env = rise * collapse;
        if (env <= 0.008f) return INF_F;

        float r = std::sqrt(p.x * p.x + p.z * p.z);
        float ang = std::atan2(p.z, p.x);

        float wing = act3IrregularWingProfile(ang);
        float yPos = std::max(0.0f, p.y);
        float baseR = 0.70f + 0.92f * std::pow(saturate(dt / 0.78f), 0.72f) * (0.78f + 0.35f * wing);
        // Graceful outward parabolic curve arching cleanly toward both left & right edges!
        float sheetR = baseR + (0.48f * yPos + 0.58f * yPos * yPos) * (0.80f + 0.35f * std::fabs(std::cos(ang)));

        // Keep front center directly over the bottle label lower so the splash frames the bottle without tearing it!
        float frontOpen = 1.0f - 0.62f * smoothstep(0.30f, 0.92f, std::sin(ang));
        float maxH = (0.28f + 1.08f * wing * frontOpen) * env;
        float thick = lerpf(0.030f, 0.010f, saturate(yPos / std::max(0.12f, maxH)));

        float dWall = std::max(std::fabs(r - sheetR) - thick, std::max(p.y - maxH, -p.y));
        float rimR = baseR + (0.48f * maxH + 0.58f * maxH * maxH) * (0.80f + 0.35f * std::fabs(std::cos(ang)));
        float dRim = std::sqrt((r - rimR) * (r - rimR) + (p.y - maxH) * (p.y - maxH)) - 0.024f * env * wing;
        return std::min(dWall, dRim) * 0.68f;
    }

    bool intersectSplash(const Ray& ray, float tMin, float tMax, float& outT, Vec3& outN) const {
        float dt = t - 13.55f;
        if (dt < 0.0f || dt > 0.80f) return false;
        float t0 = 0.0f, t1 = 0.0f;
        if (!intersectAxisCylinderInterval(ray, 3.6f, -0.02f, 2.3f, t0, t1)) return false;
        t0 = std::max(t0, tMin);
        t1 = std::min(t1, tMax);
        if (t0 > t1) return false;
        float cur = t0;
        for (int i = 0; i < 46 && cur < t1; ++i) {
            Vec3 p = ray.at(cur);
            float d = splashWingsSDF(p);
            if (d < 0.0022f) {
                constexpr float e = 0.0028f;
                outN = normalize(Vec3(
                    splashWingsSDF(p + Vec3(e, 0, 0)) - splashWingsSDF(p - Vec3(e, 0, 0)),
                    splashWingsSDF(p + Vec3(0, e, 0)) - splashWingsSDF(p - Vec3(0, e, 0)),
                    splashWingsSDF(p + Vec3(0, 0, e)) - splashWingsSDF(p - Vec3(0, 0, e))
                ));
                outT = cur;
                return true;
            }
            cur += std::max(0.005f, d);
        }
        return false;
    }

    void prepare(float timeSec, int w, int h) {
        t = timeSec;
        sunDir = normalize(Vec3(-0.46f, 0.82f, 0.34f));
        // Diagonal sunlit shaft direction streaming from upper-left-back toward underwater camera!
        shaftDir = normalize(Vec3(-0.45f, 0.78f, -0.43f));
        sunCol = Vec3(1.26f, 1.25f, 1.22f);

        // KEEP exact bottle dive & half-submerged float at 15-18 s!
        if (t < 13.55f) {
            float u = (13.55f - t) / 0.85f;
            bottleBaseY = 4.65f * u * u;
        } else {
            float dt = t - 13.55f;
            constexpr float targetFloatY = -1.02f;
            float settle = 1.0f - std::exp(-1.75f * dt) * std::cos(2.75f * dt);
            float dipPulse = -1.32f * std::sin(std::min(PI, dt * 2.1f)) * std::exp(-dt * 1.15f);
            float gentleBob = 0.065f * std::sin(1.85f * dt) * std::exp(-0.18f * dt);
            bottleBaseY = targetFloatY * settle + dipPulse + gentleBob;
        }

        float tiltRoll = (t < 13.55f)
            ? -0.065f * smoothstep(12.70f, 13.55f, t)
            : -0.065f * std::exp(-(t - 13.55f) * 1.10f) * std::cos((t - 13.55f) * 2.0f);
        float tiltYaw = 0.048f * std::sin((t - 12.7f) * 0.65f);

        bottleXf.pos = Vec3(0.0f, bottleBaseY, 0.0f);
        bottleXf.rot = Mat3::rotY(tiltYaw) * Mat3::rotZ(tiltRoll);
        bottleXf.scale = BOTTLE_SCALE;

        buildAct3Particles(particles, t, bottleBaseY, BOTTLE_SCALE);

        // KEEP exact waterline height & bottle framing!
        float camProg = smootherstep(12.70f, 18.30f, t);
        float camZ = lerpf(9.75f, 9.25f, camProg);
        Vec3 eye(lerpf(-0.14f, 0.14f, camProg), 0.0f, camZ);
        Vec3 target(0.0f, 0.08f, 0.0f);
        cam = Camera::lookAt(eye, target, Vec3(0.0f, 1.0f, 0.0f), 44.0f, w, h);
    }

    inline Vec3 evalAirSky(const Vec3& d) const {
        float up = saturate(d.y * 1.5f + 0.08f);
        Vec3 hor(0.85f, 0.935f, 0.98f);
        Vec3 zen(0.64f, 0.84f, 0.96f);
        Vec3 col = lerp(hor, zen, std::pow(up, 0.60f));
        col += sunCol * (0.14f * std::pow(saturate(dot(d, sunDir)), 12.0f));
        return col;
    }

    inline Vec3 evalUnderwaterBg(const Vec3& d) const {
        float tDown = saturate(-d.y / 0.44f);
        Vec3 nearSurf(0.42f, 0.78f, 0.91f);
        Vec3 midBlue (0.11f, 0.39f, 0.59f);
        Vec3 deepBlue(0.025f, 0.14f, 0.28f);
        return (tDown < 0.42f)
            ? lerp(nearSurf, midBlue, smootherstep(0.0f, 0.42f, tDown))
            : lerp(midBlue, deepBlue, smootherstep(0.42f, 1.0f, tDown));
    }

    inline Vec3 applyWaterAtten(const Vec3& col, float dist, float yDepth) const {
        Vec3 waterCol = evalUnderwaterBg(Vec3(0.0f, clampf(yDepth * 0.12f - 0.05f, -0.45f, 0.0f), -1.0f));
        float d = std::max(0.0f, dist);
        Vec3 trans(
            std::exp(-d * 0.032f),
            std::exp(-d * 0.015f),
            std::exp(-d * 0.009f)
        );
        return col * trans + waterCol * (Vec3(1.0f) - trans);
    }

    Vec3 traceBottleAndBg(const LabelTexture& labelTex, const Ray& r, bool isUnderwater, float& outDepth, uint8_t& outTag) const {
        BottleHit bHit;
        if (intersectBottle(r, bottleXf, 0.05f, 24.0f, bHit)) {
            outDepth = bHit.tWorld;
            outTag = (bHit.part == BP_LABEL) ? TAG_BOTTLE_LABEL : TAG_BOTTLE_OTHER;
            float caust = isUnderwater
                ? waterCaustics(Vec2(bHit.worldPos.x - bHit.worldPos.y * 0.25f, bHit.worldPos.z) * 1.35f, t)
                  * smoothstep(-2.4f, -0.05f, bHit.worldPos.y)
                : 0.0f;
            Vec3 ambCol = isUnderwater ? Vec3(0.70f, 0.89f, 0.96f) : Vec3(0.92f, 0.95f, 0.98f);
            float ior = isUnderwater ? 1.333f : 1.0f;

            Vec3 col = shadeBottleSurface(
                bHit, r, bottleXf, labelTex,
                sunDir, sunCol, ambCol,
                1.0f, 0.95f, caust, ior,
                [&](const Vec3& d) { return isUnderwater ? evalUnderwaterBg(d) : evalAirSky(d); },
                [&](const Ray& er) { return isUnderwater ? evalUnderwaterBg(er.d) : evalAirSky(er.d); }
            );
            if (isUnderwater) {
                col = applyWaterAtten(col, std::max(0.0f, bHit.tWorld - 6.8f), bHit.worldPos.y);
            }
            return col;
        }
        outDepth = 26.0f;
        outTag = TAG_SKY;
        return isUnderwater ? evalUnderwaterBg(r.d) : evalAirSky(r.d);
    }

    PixelSample tracePixel(const LabelTexture& labelTex, const Ray& ray, int px, int py) const {
        (void)px; (void)py;
        PixelSample out;

        float tAtBottleZ = (0.0f - ray.o.z) / std::min(-0.1f, ray.d.z);
        Vec3 atPlane = ray.at(tAtBottleZ);
        float waveY = splitWaveAtX(atPlane.x);
        float meniscusDist = atPlane.y - waveY;
        bool inWater = (meniscusDist < 0.0f);

        // STRICTLY MONOTONIC small smooth horizontal underwater refraction shift (NEVER doubles or splits the label!)
        // Max shift ~ 0.0065 rad (~12 px) smoothly tapering away from the waterline!
        Ray activeRay = ray;
        if (inWater) {
            float nearLine = std::exp(-std::fabs(meniscusDist) * 1.4f);
            float smoothShiftX = 0.0042f * std::sin(atPlane.y * 2.2f + t * 2.0f) * nearLine
                               - 0.0045f * clampf(atPlane.x, -1.5f, 1.5f); // gentle 1.04x underwater magnification
            float smoothShiftY = 0.0030f * std::cos(atPlane.x * 1.8f - t * 1.8f) * nearLine;
            activeRay.d = normalize(ray.d + Vec3(smoothShiftX, smoothShiftY, 0.0f));
        }

        BottleHit bHit;
        bool hasBottle = intersectBottle(activeRay, bottleXf, 0.05f, 24.0f, bHit);

        BVHHit pHit;
        bool hasPart = particles.intersect(activeRay, 0.05f, hasBottle ? bHit.tWorld : 24.0f, pHit, nullptr);
        if (hasPart) {
            if (!inWater && pHit.matId == PMAT_BUBBLE) hasPart = false;
            if (inWater && pHit.matId == PMAT_WATER_DROPLET) hasPart = false;
        }

        float tSplash = INF_F;
        Vec3 nSplash;
        bool hasSplash = (!inWater) && intersectSplash(activeRay, 0.05f, hasPart ? pHit.t : 22.0f, tSplash, nSplash);

        if (hasSplash && (!hasBottle || tSplash < bHit.tWorld)) {
            // Bright, crisp, clearly visible outward-curving liquid splash wings with bright rims & highlights,
            // refracting the bottle behind by ONLY a few pixels so the label NEVER doubles!
            out.tag = TAG_WATER;
            out.depth = tSplash;
            Vec3 p = activeRay.at(tSplash);
            Vec3 V = -activeRay.d;
            Vec3 N = nSplash;
            if (dot(N, V) < 0.0f) N = -N;
            float NoV = saturate(dot(N, V));
            float fresnel = fresnelSchlick(NoV, 0.035f);

            // Strictly minimal refraction bend (~3-4 px shimmer) so bottle text behind stays razor-single!
            Vec3 refrD;
            Vec3 behindDir = activeRay.d;
            if (refract(activeRay.d, N, 1.0f / 1.333f, refrD)) {
                behindDir = normalize(lerp(activeRay.d, normalize(refrD), 0.045f));
            }
            float bd = 24.0f; uint8_t btg = TAG_SKY;
            Vec3 behindCol = traceBottleAndBg(labelTex, Ray(p + behindDir * 0.06f, behindDir), false, bd, btg);

            // High-contrast crisp liquid splash reading clearly against bright pale-blue sky!
            // Subtle cool aqua contour darkening on inner curve + gleaming pure-white Fresnel rim & bright highlights!
            float rimEdge = std::pow(1.0f - NoV, 1.85f);
            float midCurveDark = smoothstep(0.62f, 0.22f, NoV) * (1.0f - rimEdge);
            Vec3 liquidTint = behindCol * lerp(Vec3(0.95f, 0.99f, 1.02f), Vec3(0.62f, 0.84f, 0.94f), midCurveDark * 0.55f);

            Vec3 H1 = normalize(sunDir + V);
            Vec3 H2 = normalize(normalize(Vec3(0.65f, 0.60f, 0.46f)) + V);
            float spec1 = std::pow(saturate(dot(N, H1)), 120.0f) * 4.5f;
            float spec2 = std::pow(saturate(dot(N, H2)), 48.0f) * 1.45f;

            Vec3 brightRim = Vec3(1.18f, 1.28f, 1.36f) * (rimEdge * 0.82f + fresnel * 0.45f);
            out.color = lerp(liquidTint, Vec3(1.05f, 1.12f, 1.18f), saturate(fresnel * 0.65f + rimEdge * 0.42f))
                      + sunCol * spec1 + Vec3(0.92f, 0.98f, 1.04f) * spec2 + brightRim * 0.45f;
        } else if (hasPart) {
            out.tag = TAG_PARTICLE;
            out.depth = pHit.t;
            Vec3 pc = shadeParticleHit(
                pHit, activeRay, sunDir, sunCol,
                [&](const Vec3& d) { return inWater ? evalUnderwaterBg(d) : evalAirSky(d); },
                [&](const Ray& br) {
                    float bd = 24.0f; uint8_t btg = TAG_SKY;
                    return traceBottleAndBg(labelTex, br, inWater, bd, btg);
                }
            );
            if (inWater) pc = applyWaterAtten(pc, std::max(0.0f, pHit.t - 5.5f), pHit.pos.y);
            out.color = pc;
        } else if (hasBottle) {
            out.color = traceBottleAndBg(labelTex, activeRay, inWater, out.depth, out.tag);
        } else {
            out.depth = 26.0f;
            out.tag = TAG_SKY;
            if (!inWater) {
                Vec3 sky = evalAirSky(ray.d);
                if (meniscusDist < 0.22f) {
                    float band = smoothstep(0.22f, 0.0f, meniscusDist);
                    Vec3 wn = waterNormal(atPlane.x * 1.4f, -meniscusDist * 14.0f);
                    float ripSpec = std::pow(saturate(dot(wn, normalize(sunDir - ray.d))), 90.0f);
                    Vec3 surfTint = lerp(sky, Vec3(0.56f, 0.84f, 0.95f), 0.35f) + sunCol * (ripSpec * 0.85f);
                    sky = lerp(sky, surfTint, band * 0.55f);
                }
                out.color = sky;
            } else {
                out.color = evalUnderwaterBg(activeRay.d);
                if (meniscusDist > -0.18f) {
                    float underBand = smoothstep(-0.18f, 0.0f, meniscusDist);
                    Vec3 wn = waterNormal(atPlane.x * 1.5f, meniscusDist * 12.0f);
                    float glint = std::pow(saturate(wn.x * 0.5f + 0.5f), 3.0f);
                    out.color = lerp(out.color, Vec3(0.68f, 0.92f, 1.00f) * (0.90f + 0.25f * glint), underBand * 0.42f);
                }
            }
        }

        // Thin crisp waterline meniscus
        float menLine = std::exp(-std::pow(meniscusDist / 0.013f, 2.0f));
        if (menLine > 0.02f) {
            float darkLip = std::exp(-std::pow((meniscusDist + 0.014f) / 0.011f, 2.0f));
            out.color *= (1.0f - darkLip * 0.26f);
            out.color = lerp(out.color, Vec3(0.88f, 0.97f, 1.00f), menLine * 0.50f);
        }

        return out;
    }

    // CLEARLY VISIBLE diagonal underwater VOLUMETRIC LIGHT SHAFTS (#D9F5FF) shadow-occluded by the bottle!
    Vec3 traceVolumetric(const Ray& ray, float maxDist, float jitter) const {
        float tAtBottleZ = (0.0f - ray.o.z) / std::min(-0.1f, ray.d.z);
        Vec3 atPlane = ray.at(tAtBottleZ);
        if (atPlane.y >= splitWaveAtX(atPlane.x)) return Vec3(0.0f);

        float dist = std::min(maxDist, 16.5f);
        constexpr int STEPS = 18;
        float stepLen = dist / float(STEPS);
        // Forward-scattering along shaftDir makes the diagonal light beams unmistakably luminous!
        float phase = 0.20f + 0.72f * henyeyGreenstein(dot(ray.d, shaftDir), 0.58f);

        Vec3 acc(0.0f);
        for (int i = 0; i < STEPS; ++i) {
            float s = (float(i) + jitter) * stepLen;
            Vec3 p = ray.at(s);
            if (p.y > -0.02f) continue;

            // Project upward along diagonal shaftDir onto rippled water surface y=0 -> crisp diagonal curtains!
            float tUp = -p.y / std::max(0.25f, shaftDir.y);
            Vec2 surfXZ(p.x + shaftDir.x * tUp, p.z + shaftDir.z * tUp);

            // Distinct bold volumetric sunlight ribbons (~2x brighter & sharper contrast!) slicing diagonally down!
            float b1 = std::pow(0.5f + 0.5f * std::sin(surfXZ.x * 2.15f + surfXZ.y * 0.55f + t * 0.42f), 3.8f);
            float b2 = std::pow(0.5f + 0.5f * std::sin(surfXZ.x * 3.85f - surfXZ.y * 0.85f - t * 0.34f + 1.3f), 4.8f);
            float b3 = std::pow(0.5f + 0.5f * std::sin(surfXZ.x * 1.25f + t * 0.22f - 0.8f), 3.0f);
            float zEnv = std::exp(-std::pow(surfXZ.y * 0.15f, 2.0f));
            float depthAtten = std::exp(p.y * 0.16f);

            // Real 3D bottle shadow cuts a crisp dark shadow beam behind the EcoBe bottle!
            float vis = bottleOccluded(Ray(p, shaftDir), bottleXf, 0.06f, 9.0f) ? 0.04f : 1.0f;
            float intensity = (0.03f + 1.15f * b1 + 0.85f * b2 + 0.48f * b3) * zEnv * depthAtten * vis;
            acc += Vec3(0.58f, 0.94f, 1.12f) * (intensity * phase * 0.135f * stepLen);
        }
        return acc;
    }
};

// ============================================================================
// ACT 4 (18.3 - 25.0 s): Serenity — High-Contrast Hero Packshot
// - KEEP exact bottle size (~366 px wide), position (x=357..723, y=455..1345) & text positions!
// - Seamless soft misty horizon (NO hard horizontal line cutting off tree trunks!)
// - Greener, more varied organic foliage canopies, fewer bare grey trunks
// - Reflection fades cleanly within ~250 px below bottle so tagline at y~1500 is razor readable
// - Stronger grounding contact shadow under the bottle
// - Cleaner floating spheres without distracting miniature dark tree silhouettes
// ============================================================================
struct Act4Resources {
    FractalForest forest;
    std::vector<float> fullLeafGrowth;
    bool ready = false;

    void ensureInit() {
        if (ready) return;
        buildAct4Forest(forest);
        fullLeafGrowth.assign(forest.trees.size(), 1.0f);
        ready = true;
    }
};

struct Act4FrameState {
    float t = 18.5f;
    BottleTransform bottleXf;
    SceneBVH particles;
    Vec3 keyLightDir;
    Vec3 keyLightCol;
    Vec3 skyZenith;
    Vec3 skyHorizon;
    Camera cam;

    int bgW = 0, bgH = 0;
    std::vector<Vec3> bgBokeh;

    inline Vec3 evalSky(const Vec3& d) const {
        float up = saturate(d.y * 1.4f + 0.12f);
        Vec3 col = lerp(skyHorizon, skyZenith, std::pow(up, 0.60f));
        float softKey = std::pow(saturate(dot(d, keyLightDir)), 8.0f);
        col += Vec3(0.14f, 0.16f, 0.18f) * softKey;
        return col;
    }

    // Soft bright studio environment for floating spheres (avoids distracting dark miniature trees inside orbs!)
    inline Vec3 evalCleanSphereEnv(const Vec3& d) const {
        Vec3 sky = evalSky(d);
        // Gentle lush botanical sage hint on outer left/right flanks without sharp dark trunks
        float sideGreen = smoothstep(0.18f, 0.65f, std::fabs(d.x)) * smoothstep(-0.15f, 0.25f, d.y) * smoothstep(0.65f, 0.15f, d.y);
        return lerp(sky, Vec3(0.52f, 0.78f, 0.64f), sideGreen * 0.28f);
    }

    Vec3 sampleBlurredBackground(const Vec3& dir) const {
        if (bgW <= 0 || bgH <= 0) return evalSky(dir);
        float denom = dot(dir, cam.forward);
        if (denom <= 0.08f) return evalSky(dir);
        float u = dot(dir, cam.right) / (denom * cam.aspect * cam.tanHalfFovY);
        float v = dot(dir, cam.up) / (denom * cam.tanHalfFovY);
        float px = (u * 0.5f + 0.5f) * float(bgW) - 0.5f;
        float py = (0.5f - v * 0.5f) * float(bgH) - 0.5f;
        if (px < 0.0f || px >= float(bgW - 1) || py < 0.0f || py >= float(bgH - 1)) {
            return evalSky(dir);
        }
        int x0 = int(std::floor(px)), y0 = int(std::floor(py));
        float tx = px - float(x0), ty = py - float(y0);
        const Vec3& c00 = bgBokeh[size_t(y0) * bgW + x0];
        const Vec3& c10 = bgBokeh[size_t(y0) * bgW + x0 + 1];
        const Vec3& c01 = bgBokeh[size_t(y0 + 1) * bgW + x0];
        const Vec3& c11 = bgBokeh[size_t(y0 + 1) * bgW + x0 + 1];
        return lerp(lerp(c00, c10, tx), lerp(c01, c11, tx), ty);
    }

    Vec3 evalSoftCanopyEnv(const Vec3& dir) const {
        if (dir.z < -0.15f && dir.y > -0.05f && dir.y < 0.55f) {
            float denom = dot(dir, cam.forward);
            if (denom > 0.25f) {
                float u = dot(dir, cam.right) / (denom * cam.aspect * cam.tanHalfFovY);
                float v = dot(dir, cam.up) / (denom * cam.tanHalfFovY);
                if (std::fabs(u) < 0.98f && std::fabs(v) < 0.98f) {
                    return sampleBlurredBackground(dir);
                }
            }
        }
        return evalSky(dir);
    }

    Vec3 floorNormal(const Vec3& p, float dist) const {
        float prefilter = 1.0f / (1.0f + dist * dist * 0.015f);
        float r = std::sqrt(p.x * p.x + p.z * p.z);
        Vec2 radial = r > 1e-3f ? Vec2(p.x / r, p.z / r) : Vec2(1.0f, 0.0f);
        Vec2 flow = radial * 0.24f + Vec2(0.18f, -0.08f);
        FlowSample fl = sampleFlowMap(Vec2(p.x, p.z) * 0.65f, flow, t - 18.3f, 2.6f);
        // Calm ripples slightly behind tagline zone (p.z > 2.2) so typography is super clean
        float calmTag = 1.0f - 0.65f * smoothstep(1.8f, 3.6f, p.z);
        float ring = std::sin(r * 5.8f - (t - 18.3f) * 2.6f) * std::exp(-r * 0.45f) * 0.014f * prefilter * calmTag;
        return normalize(Vec3(
            -fl.grad.x * 0.017f * prefilter * calmTag - radial.x * ring,
            1.0f,
            -fl.grad.y * 0.017f * prefilter * calmTag - radial.y * ring
        ));
    }

    // Bright clean background transmission for the crystal-clear glass base & shoulder
    Vec3 sampleFloorSimple(const Ray& r) const {
        if (r.d.y < -0.005f) {
            float tf = -r.o.y / r.d.y;
            if (tf > 0.0f && tf < 28.0f) {
                Vec3 p = r.at(tf);
                float minTex = fbm2(Vec2(p.x * 0.7f, p.z * 0.7f), 3);
                Vec3 fCol = lerp(Vec3(0.82f, 0.90f, 0.95f), Vec3(0.92f, 0.96f, 0.99f), minTex);
                return lerp(fCol, skyHorizon, smoothstep(5.0f, 16.0f, tf));
            }
        }
        return evalSoftCanopyEnv(r.d);
    }

    void prepare(const Act4Resources& res, float timeSec, int w, int h) {
        t = timeSec;
        keyLightDir = normalize(Vec3(-0.58f, 0.70f, 0.42f));
        keyLightCol = Vec3(1.26f, 1.28f, 1.30f);
        skyHorizon  = Vec3(0.86f, 0.935f, 0.975f); // seamless luminous #E7F4FA misty horizon
        skyZenith   = Vec3(0.68f, 0.85f, 0.95f);

        // KEEP exact bottle framing (366 px wide, x=357..723, y=455..1345)!
        float push = smootherstep(18.3f, 21.6f, t);
        float camZ = lerpf(13.70f, 13.05f, push);
        Vec3 eye(lerpf(-0.28f, 0.16f, push), lerpf(1.86f, 1.82f, push), camZ);
        Vec3 target(0.0f, 1.638f, 0.0f);
        cam = Camera::lookAt(eye, target, Vec3(0.0f, 1.0f, 0.0f), 34.0f, w, h);

        float yaw = lerpf(-0.055f, 0.045f, push);
        bottleXf.pos = Vec3(0.0f, 0.0f, 0.0f);
        bottleXf.rot = Mat3::rotY(yaw);
        bottleXf.scale = 0.78f;

        buildAct4Particles(particles, t);

        // Render lush varied sunlit green trees into half-res bokeh buffer with SOFT MISTY HORIZON FADE
        // so lower tree trunks dissolve smoothly into the luminous mist (ZERO hard floor cutoff line!)
        bgW = std::max(64, w / 2);
        bgH = std::max(64, h / 2);
        bgBokeh.assign(size_t(bgW) * size_t(bgH), Vec3(0.0f));

        for (int y = 0; y < bgH; ++y) {
            for (int x = 0; x < bgW; ++x) {
                Ray r = cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, bgW, bgH);
                Vec3 col = evalSky(r.d);
                BVHHit th;
                if (res.forest.bvh.intersect(r, 3.0f, 28.0f, th, res.fullLeafGrowth.data())) {
                    Vec3 N = th.normal;
                    float NoL = saturate(dot(N, keyLightDir));
                    Vec3 tc;
                    if (th.type == PRIM_CAPSULE) {
                        // Softer warm-olive woody bark (less dark grey vertical bars!)
                        Vec3 bark(0.24f, 0.22f, 0.17f);
                        tc = bark * (0.48f + 0.65f * NoL);
                    } else {
                        // Richer vibrant sunlit botanical spring-sage & emerald green foliage!
                        Vec3 leafBase = lerp(Vec3(0.14f, 0.42f, 0.18f), Vec3(0.36f, 0.64f, 0.30f), th.extra);
                        leafBase = lerp(leafBase, Vec3(0.52f, 0.76f, 0.40f), th.vein * 0.48f);
                        float sss = 0.36f * std::pow(saturate(dot(-r.d, -keyLightDir) * 0.5f + 0.5f), 2.0f);
                        tc = leafBase * (0.48f + 0.72f * NoL) + Vec3(0.38f, 0.68f, 0.32f) * sss;
                    }
                    float distMist = saturate((th.t - 5.5f) / 14.0f);
                    // Vertical ground mist smoothly dissolves lower trunks into skyHorizon BEFORE y = 0!
                    float trunkBaseFade = 1.0f - smootherstep(-0.15f, 1.55f, th.pos.y);
                    float totalMist = saturate(0.14f + 0.24f * distMist + 0.86f * trunkBaseFade);
                    col = lerp(tc, skyHorizon, totalMist);
                }
                // Soft misty horizon veil right around eye-level horizon band (eliminates any horizontal seam!)
                float horizonMist = smootherstep(0.08f, -0.05f, r.d.y);
                col = lerp(col, skyHorizon, horizonMist * 0.92f);
                bgBokeh[size_t(y) * bgW + x] = col;
            }
        }
        applySoftTreeBokeh(bgBokeh, bgW, bgH, float(w) / 1080.0f);
    }

    Vec3 traceFloorReflection(const LabelTexture& labelTex, const Ray& reflRay) const {
        BottleHit bHit;
        bool hasB = intersectBottle(reflRay, bottleXf, 0.02f, 22.0f, bHit);
        BVHHit pHit;
        bool hasP = particles.intersect(reflRay, 0.02f, hasB ? bHit.tWorld : 22.0f, pHit, nullptr);

        if (hasP) {
            return shadeParticleHit(
                pHit, reflRay, keyLightDir, keyLightCol,
                [&](const Vec3& d) { return evalCleanSphereEnv(d); },
                [&](const Ray& br) { return evalCleanSphereEnv(br.d); }
            );
        }
        if (hasB) {
            return shadeBottleSurface(
                bHit, reflRay, bottleXf, labelTex,
                keyLightDir, keyLightCol, Vec3(0.88f, 0.92f, 0.96f),
                1.0f, 0.94f, 0.0f, 1.0f,
                [&](const Vec3& d) { return evalSoftCanopyEnv(d); },
                [&](const Ray& er) { return evalSoftCanopyEnv(er.d); }
            );
        }
        return evalSoftCanopyEnv(reflRay.d);
    }

    PixelSample tracePixel(const LabelTexture& labelTex, const Ray& ray, int px, int py, bool highQuality) const {
        (void)px; (void)py;
        PixelSample out;
        float bestT = 32.0f;
        int winner = 0;

        BottleHit bHit;
        if (intersectBottle(ray, bottleXf, 0.02f, bestT, bHit)) {
            bestT = bHit.tWorld;
            winner = 1;
        }

        BVHHit pHit;
        if (particles.intersect(ray, 0.02f, bestT, pHit, nullptr)) {
            bestT = pHit.t;
            winner = 2;
        }

        float tFloor = INF_F;
        if (ray.d.y < -1e-4f) {
            float tf = -ray.o.y / ray.d.y;
            if (tf > 0.02f && tf < bestT) {
                tFloor = tf;
                bestT = tf;
                winner = 3;
            }
        }

        out.depth = bestT;

        if (winner == 0) {
            out.tag = TAG_SKY;
            out.color = sampleBlurredBackground(ray.d);
            return out;
        }

        if (winner == 2) {
            // Photorealistic floating crystal water spheres: real inverted refractive lens background,
            // crisp darker refractive rim, and 3 distinct studio highlights (softbox spot, rim glint, internal caustic)!
            out.tag = TAG_PARTICLE;
            Vec3 N = pHit.normal;
            Vec3 V = -ray.d;
            if (dot(N, V) < 0.0f) N = -N;
            float NoV = saturate(dot(N, V));
            float fresnel = fresnelSchlick(NoV, 0.024f);

            // Real spherical convex lens refraction INVERTS the studio horizon, green canopy & wet floor!
            Vec3 d1;
            Vec3 exitD = ray.d;
            if (refract(ray.d, N, 1.0f / 1.333f, d1)) {
                d1 = normalize(d1);
                Vec3 nExit = normalize(N - d1 * (2.0f * dot(N, d1)));
                Vec3 d2;
                if (refract(d1, -nExit, 1.333f, d2)) exitD = normalize(d2);
                else exitD = d1;
            }
            // True physical spherical-lens inversion (exitD already inverts top->floor, bottom->sky!):
            Vec3 lensDir = normalize(Vec3(exitD.x * 1.15f, exitD.y * 1.28f - 0.06f, exitD.z));
            Vec3 invBg;
            if (lensDir.y < -0.05f) {
                // Inverted wet floor horizon band inside upper belly of sphere
                invBg = lerp(Vec3(0.42f, 0.66f, 0.78f), Vec3(0.24f, 0.48f, 0.44f), smoothstep(-0.05f, -0.35f, lensDir.y));
            } else {
                // Inverted bright sky + subtle soft green botanical horizon fringe
                invBg = lerp(Vec3(0.32f, 0.62f, 0.52f), evalSky(lensDir) * 1.12f, smoothstep(0.0f, 0.30f, lensDir.y));
            }

            // Crisp darker optical refractive rim so spheres pop like real glass/water orbs (NOT flat blue balls!)
            float darkRim = smoothstep(0.62f, 0.14f, NoV) * (1.0f - fresnel * 0.7f);
            Vec3 refrCol = lerp(invBg * Vec3(0.88f, 0.96f, 1.00f), Vec3(0.10f, 0.30f, 0.44f), darkRim * 0.68f);

            // Highlight 1: Bright concentrated upper-left studio softbox catchlight
            Vec3 H1 = normalize(keyLightDir + V);
            float spotKey = std::pow(saturate(dot(N, H1)), 220.0f) * 5.2f + std::pow(saturate(dot(N, H1)), 42.0f) * 0.55f;
            // Highlight 2: Crisp secondary upper-right studio rim glint
            Vec3 rimL = normalize(Vec3(0.76f, 0.46f, 0.45f));
            Vec3 H2 = normalize(rimL + V);
            float spotRim = std::pow(saturate(dot(N, H2)), 140.0f) * 2.8f;
            // Highlight 3: Focused luminous internal caustic crescent on lower-right opposing rim!
            float causticArc = std::pow(saturate(dot(-N, keyLightDir) * 0.58f + 0.42f), 4.0f) * smoothstep(0.08f, 0.58f, NoV);

            Vec3 reflCol = evalSky(reflect(ray.d, N)) * 1.08f;
            out.color = lerp(refrCol, reflCol, saturate(fresnel * 1.10f))
                      + Vec3(1.0f, 1.0f, 1.0f) * spotKey
                      + Vec3(0.86f, 0.96f, 1.02f) * spotRim
                      + Vec3(0.62f, 0.94f, 1.12f) * (causticArc * 0.85f);
            return out;
        }

        if (winner == 1) {
            out.tag = (bHit.part == BP_LABEL) ? TAG_BOTTLE_LABEL : TAG_BOTTLE_OTHER;
            float floorAO = 0.82f + 0.18f * smoothstep(0.0f, 0.28f, bHit.worldPos.y);
            out.color = shadeBottleSurface(
                bHit, ray, bottleXf, labelTex,
                keyLightDir, keyLightCol, Vec3(0.90f, 0.93f, 0.97f),
                1.0f, floorAO, 0.0f, 1.0f,
                [&](const Vec3& d) { return (d.y < -0.02f) ? Vec3(0.84f, 0.91f, 0.96f) : evalSoftCanopyEnv(d); },
                [&](const Ray& er) { return sampleFloorSimple(er); }
            );
            return out;
        }

        // WET REFLECTIVE STUDIO FLOOR:
        // - Stronger grounding contact shadow & soft studio cast shadow
        // - Crisp planar reflection fading smoothly within ~250 px below bottle (p.z = 0..2.8) so tagline stays ultra-readable!
        // - Seamless soft misty horizon blend (NO hard line cutting off tree trunks!)
        out.tag = TAG_TERRAIN;
        Vec3 p = ray.at(tFloor);
        Vec3 N = floorNormal(p, tFloor);
        Vec3 V = -ray.d;
        float NoV = saturate(dot(N, V));

        float mineral = fbm2(Vec2(p.x * 0.82f, p.z * 0.82f), 4);
        float vein = ridgedFbm2(Vec2(p.x * 0.40f + 1.8f, p.z * 0.40f - 1.1f), 3);
        Vec3 floorAlbedo = lerp(Vec3(0.74f, 0.85f, 0.92f), Vec3(0.87f, 0.94f, 0.98f), 0.55f * mineral + 0.45f * vein);

        // 1. Deterministic 7-tap area-light soft shadows (deeper, more grounded cast shadow to right-rear!)
        float shadowVis = 1.0f;
        {
            Vec3 T, B;
            makeONB(keyLightDir, T, B);
            static constexpr float VX[7] = { 0.000f,  0.460f, -0.352f, -0.352f,  0.760f, -0.680f,  0.140f };
            static constexpr float VY[7] = { 0.000f,  0.220f,  0.480f, -0.580f, -0.340f,  0.520f, -0.850f };
            int sSamples = highQuality ? 7 : 2;
            float visAcc = 0.0f;
            for (int s = 0; s < sSamples; ++s) {
                Vec3 lDir = normalize(keyLightDir + (T * VX[s] + B * VY[s]) * 0.140f);
                Ray sr(p + Vec3(0.0f, 0.015f, 0.0f), lDir);
                if (bottleOccluded(sr, bottleXf, 0.02f, 11.0f)) {
                    visAcc += 0.10f; // strong studio grounding shadow
                } else if (particles.occluded(sr, 0.02f, 11.0f, nullptr)) {
                    visAcc += 0.72f;
                } else {
                    visAcc += 1.0f;
                }
            }
            shadowVis = visAcc / float(sSamples);
        }

        // 2. STRONGER grounding CONTACT SHADOW + ray-traced hemisphere AO right under the bottle base!
        float rFromBottle = length(Vec2(p.x, p.z));
        float ao = 1.0f;
        if (rFromBottle < 2.6f) {
            if (highQuality) {
                static constexpr float AO_AZ[6] = {0.0f, 1.047f, 2.094f, 3.141f, 4.188f, 5.236f};
                float occ = 0.0f;
                for (int s = 0; s < 6; ++s) {
                    Vec3 aoDir = normalize(Vec3(std::cos(AO_AZ[s]) * 0.72f, 0.69f, std::sin(AO_AZ[s]) * 0.72f));
                    if (bottleOccluded(Ray(p + Vec3(0.0f, 0.015f, 0.0f), aoDir), bottleXf, 0.015f, 1.40f)) {
                        occ += 1.0f;
                    }
                }
                ao = 1.0f - 0.66f * (occ / 6.0f);
            }
            // Crisp dark physical contact shadow directly hugging the 0.78-radius heavy glass base!
            float tightContact = smoothstep(1.06f, 0.76f, rFromBottle);
            float softHalo = smoothstep(1.55f, 0.78f, rFromBottle);
            ao *= (1.0f - 0.56f * tightContact) * (1.0f - 0.22f * softHalo);
        }

        float NoL = saturate(dot(N, keyLightDir));
        Vec3 baseFloor = floorAlbedo * (Vec3(0.38f, 0.44f, 0.49f) * ao + keyLightCol * (0.62f * NoL * shadowVis));

        // 3. Clearly visible PLANAR REFLECTION for ~180 px beneath the bottle (p.z = 0..2.35),
        //    then fading cleanly to zero BEFORE the tagline at y=1490 (p.z >= 2.85)!
        Vec3 R = reflect(ray.d, N);
        if (R.y < 0.005f) R.y = 0.005f;
        Vec3 reflCol = traceFloorReflection(labelTex, Ray(p + Vec3(0.0f, 0.012f, 0.0f), normalize(R)));

        float fresnel = fresnelSchlick(NoV, 0.048f);
        // Full strong reflection across ~180 px below bottle base, fading cleanly right before y=1490 tagline!
        float distFadeBelow = smootherstep(3.30f, 1.10f, p.z);
        float sideFade = smoothstep(2.6f, 0.45f, std::fabs(p.x));
        float reflW = saturate(0.76f * distFadeBelow * sideFade + fresnel * 0.22f * distFadeBelow);
        // Keep tight dark contact crease ONLY directly beneath the 0.78-radius glass rim (not erasing reflection!)
        reflW *= lerpf(0.32f, 1.0f, smoothstep(0.74f, 0.88f, rFromBottle));

        Vec3 col = lerp(baseFloor, reflCol, reflW);

        Vec3 H = normalize(keyLightDir + V);
        col += keyLightCol * (std::pow(saturate(dot(N, H)), 140.0f) * 0.30f * shadowVis * distFadeBelow);

        // Seamless soft misty horizon blend matching bgBokeh's skyHorizon (ZERO hard horizontal cutoff line!)
        float horizFog = smootherstep(13.8f, 22.5f, tFloor);
        out.color = lerp(col, skyHorizon, horizFog);
        return out;
    }

    Vec3 traceVolumetric(const Ray& ray, float maxDist, float jitter) const {
        if (maxDist < 12.0f) return Vec3(0.0f);
        constexpr int STEPS = 8;
        float startS = 13.5f;
        float endS = std::min(maxDist, 22.0f);
        if (endS <= startS) return Vec3(0.0f);
        float stepLen = (endS - startS) / float(STEPS);
        float phase = henyeyGreenstein(dot(ray.d, keyLightDir), 0.55f);

        Vec3 acc(0.0f);
        for (int i = 0; i < STEPS; ++i) {
            float s = startS + (float(i) + jitter) * stepLen;
            Vec3 p = ray.at(s);
            if (p.y < 0.2f) continue;
            float hMask = std::exp(-std::pow((p.y - 2.6f) / 2.2f, 2.0f));
            acc += Vec3(0.65f, 0.85f, 0.96f) * (hMask * phase * 0.011f * stepLen);
        }
        return acc;
    }
};
