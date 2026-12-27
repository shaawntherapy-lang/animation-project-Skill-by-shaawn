#pragma once

#include "math_utils.h"
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>

struct LabelTexture {
    uint32_t w = 0, h = 0;
    std::vector<Vec3> linearRgb;

    bool load(const std::string& path) {
        FILE* f = std::fopen(path.c_str(), "rb");
        if (!f) return false;
        if (std::fread(&w, sizeof(uint32_t), 1, f) != 1 ||
            std::fread(&h, sizeof(uint32_t), 1, f) != 1) {
            std::fclose(f);
            return false;
        }
        std::vector<uint8_t> raw(size_t(w) * size_t(h) * 3);
        if (std::fread(raw.data(), 1, raw.size(), f) != raw.size()) {
            std::fclose(f);
            return false;
        }
        std::fclose(f);
        linearRgb.resize(size_t(w) * size_t(h));
        for (size_t i = 0; i < linearRgb.size(); ++i) {
            linearRgb[i] = Vec3(
                srgbToLinear(raw[i * 3 + 0] * (1.0f / 255.0f)),
                srgbToLinear(raw[i * 3 + 1] * (1.0f / 255.0f)),
                srgbToLinear(raw[i * 3 + 2] * (1.0f / 255.0f))
            );
        }
        return true;
    }

    Vec3 sample(float u, float v) const {
        if (w == 0 || h == 0) return Vec3(0.45f, 0.76f, 0.92f);
        u = fractf(u);
        v = clampf(v, 0.001f, 0.999f);
        float fx = u * float(w) - 0.5f;
        float fy = v * float(h) - 0.5f;
        int x0 = int(std::floor(fx));
        int y0 = int(std::floor(fy));
        float tx = fx - float(x0);
        float ty = fy - float(y0);
        auto wrapX = [&](int x) { int r = x % int(w); return r < 0 ? r + int(w) : r; };
        auto clampY = [&](int y) { return y < 0 ? 0 : (y >= int(h) ? int(h) - 1 : y); };
        int ax0 = wrapX(x0), ax1 = wrapX(x0 + 1);
        int ay0 = clampY(y0), ay1 = clampY(y0 + 1);
        const Vec3& c00 = linearRgb[size_t(ay0) * w + ax0];
        const Vec3& c10 = linearRgb[size_t(ay0) * w + ax1];
        const Vec3& c01 = linearRgb[size_t(ay1) * w + ax0];
        const Vec3& c11 = linearRgb[size_t(ay1) * w + ax1];
        return lerp(lerp(c00, c10, tx), lerp(c01, c11, tx), ty);
    }
};

// Exact EcoBe Hyaluronic Acid Boosting Ampoule proportions from assets/product.jpg
namespace BottleDims {
    constexpr float R_BODY           = 1.000f;
    constexpr float Y_GLASS_BASE_TOP = 0.338f;
    constexpr float Y_LABEL_TOP      = 2.665f;
    constexpr float Y_GLASS_TOP      = 2.898f;
    constexpr float R_CAP            = 0.597f;
    constexpr float Y_CAP_TOP        = 3.846f;
    constexpr float R_BULB_COLLAR    = 0.410f;
    constexpr float Y_BULB_COLLAR    = 4.020f;
    constexpr float R_BULB_STEM      = 0.295f;
    constexpr float Y_BULB_DOME_C    = 4.560f;
    constexpr float Y_TOTAL          = 4.855f;
    constexpr float GLASS_IOR        = 1.515f;
}

enum BottlePart : uint8_t {
    BP_NONE       = 0,
    BP_GLASS_BASE = 1,
    BP_LABEL      = 2,
    BP_GLASS_TOP  = 3,
    BP_CAP        = 4,
    BP_BULB       = 5
};

struct BottleTransform {
    Vec3 pos{0.0f, 0.0f, 0.0f};
    Mat3 rot = Mat3::identity();
    float scale = 1.0f;

    Ray toLocal(const Ray& worldRay) const {
        float invS = 1.0f / scale;
        Vec3 o = rot.mulT(worldRay.o - pos) * invS;
        Vec3 d = rot.mulT(worldRay.d);
        return Ray(o, d);
    }
    Vec3 pointToWorld(const Vec3& lp) const { return pos + rot.mul(lp * scale); }
    Vec3 dirToWorld(const Vec3& ld) const { return rot.mul(ld); }
};

struct BottleHit {
    float tWorld = INF_F;
    float tLocal = INF_F;
    Vec3 localPos;
    Vec3 localNormal;
    Vec3 worldPos;
    Vec3 worldNormal;
    BottlePart part = BP_NONE;
    bool hit = false;
};

inline float bottleBodySDF(const Vec3& p) {
    constexpr float bevel = 0.044f;
    float r = std::sqrt(p.x * p.x + p.z * p.z);
    float halfH = 0.5f * BottleDims::Y_GLASS_TOP;
    float dy = std::fabs(p.y - halfH) - (halfH - bevel);
    float dr = r - (BottleDims::R_BODY - bevel);
    float outD = std::sqrt(std::max(dr, 0.0f) * std::max(dr, 0.0f) + std::max(dy, 0.0f) * std::max(dy, 0.0f));
    float inD = std::min(std::max(dr, dy), 0.0f);
    return outD + inD - bevel;
}

inline float bottleCapSDF(const Vec3& p) {
    constexpr float bevel = 0.025f;
    float r = std::sqrt(p.x * p.x + p.z * p.z);
    float cy = 0.5f * (BottleDims::Y_GLASS_TOP + BottleDims::Y_CAP_TOP);
    float halfH = 0.5f * (BottleDims::Y_CAP_TOP - BottleDims::Y_GLASS_TOP);
    float dy = std::fabs(p.y - cy) - (halfH - bevel);
    float dr = r - (BottleDims::R_CAP - bevel);
    float outD = std::sqrt(std::max(dr, 0.0f) * std::max(dr, 0.0f) + std::max(dy, 0.0f) * std::max(dy, 0.0f));
    float inD = std::min(std::max(dr, dy), 0.0f);
    return outD + inD - bevel;
}

inline float bottleBulbRadiusAtY(float y) {
    if (y >= BottleDims::Y_BULB_DOME_C) {
        float dy = y - BottleDims::Y_BULB_DOME_C;
        return std::sqrt(std::max(0.0f, BottleDims::R_BULB_STEM * BottleDims::R_BULB_STEM - dy * dy));
    }
    if (y >= BottleDims::Y_BULB_COLLAR) {
        float f = (y - BottleDims::Y_BULB_COLLAR) / (BottleDims::Y_BULB_DOME_C - BottleDims::Y_BULB_COLLAR);
        return lerpf(BottleDims::R_BULB_STEM * 1.035f, BottleDims::R_BULB_STEM, f);
    }
    float u = saturate((y - BottleDims::Y_CAP_TOP) / (BottleDims::Y_BULB_COLLAR - BottleDims::Y_CAP_TOP));
    float flare = (1.0f - u) * (1.0f - u);
    return BottleDims::R_BULB_STEM * 1.035f + (BottleDims::R_BULB_COLLAR - BottleDims::R_BULB_STEM * 1.035f) * flare;
}

inline float bottleBulbSDF(const Vec3& p) {
    float r = std::sqrt(p.x * p.x + p.z * p.z);
    if (p.y >= BottleDims::Y_BULB_DOME_C) {
        float dy = p.y - BottleDims::Y_BULB_DOME_C;
        return std::sqrt(r * r + dy * dy) - BottleDims::R_BULB_STEM;
    }
    if (p.y < BottleDims::Y_CAP_TOP) {
        float dr = std::max(0.0f, r - BottleDims::R_BULB_COLLAR);
        float dy = BottleDims::Y_CAP_TOP - p.y;
        return std::sqrt(dr * dr + dy * dy);
    }
    float profR = bottleBulbRadiusAtY(p.y);
    float slopeScale = (p.y < BottleDims::Y_BULB_COLLAR) ? 0.60f : 0.98f;
    return (r - profR) * slopeScale;
}

inline bool intersectAxisCylinderInterval(const Ray& r, float radius, float yMin, float yMax, float& t0, float& t1) {
    float a = r.d.x * r.d.x + r.d.z * r.d.z;
    float b = r.o.x * r.d.x + r.o.z * r.d.z;
    float c = r.o.x * r.o.x + r.o.z * r.o.z - radius * radius;
    float tc0 = -INF_F, tc1 = INF_F;
    if (a > 1e-10f) {
        float disc = b * b - a * c;
        if (disc < 0.0f) return false;
        float s = std::sqrt(disc);
        tc0 = (-b - s) / a;
        tc1 = (-b + s) / a;
    } else {
        if (c > 0.0f) return false;
    }
    float ty0 = -INF_F, ty1 = INF_F;
    if (std::fabs(r.d.y) > 1e-10f) {
        float invY = 1.0f / r.d.y;
        float a0 = (yMin - r.o.y) * invY;
        float a1 = (yMax - r.o.y) * invY;
        ty0 = std::min(a0, a1);
        ty1 = std::max(a0, a1);
    } else {
        if (r.o.y < yMin || r.o.y > yMax) return false;
    }
    t0 = std::max(tc0, ty0);
    t1 = std::min(tc1, ty1);
    return t1 >= std::max(t0, 0.0f);
}

inline Vec3 calcGrad(const Vec3& p, float (*sdf)(const Vec3&)) {
    constexpr float e = 1e-4f;
    return normalize(Vec3(
        sdf(p + Vec3(e, 0, 0)) - sdf(p - Vec3(e, 0, 0)),
        sdf(p + Vec3(0, e, 0)) - sdf(p - Vec3(0, e, 0)),
        sdf(p + Vec3(0, 0, e)) - sdf(p - Vec3(0, 0, e))
    ));
}

inline bool intersectBottle(const Ray& worldRay, const BottleTransform& xf, float tMinWorld, float tMaxWorld, BottleHit& out) {
    Ray lr = xf.toLocal(worldRay);
    float tMin = tMinWorld / xf.scale;
    float tMax = tMaxWorld / xf.scale;

    float bt0, bt1;
    if (!intersectAxisCylinderInterval(lr, BottleDims::R_BODY + 0.01f, -0.01f, BottleDims::Y_TOTAL + 0.01f, bt0, bt1)) {
        return false;
    }
    if (bt0 > tMax || bt1 < tMin) return false;

    float bestT = tMax;
    BottlePart bestPart = BP_NONE;
    Vec3 bestPos, bestN;

    auto marchSubpart = [&](float rad, float yLo, float yHi, float (*sdf)(const Vec3&), BottlePart tag) {
        float s0, s1;
        if (!intersectAxisCylinderInterval(lr, rad, yLo, yHi, s0, s1)) return;
        s0 = std::max(s0, tMin);
        s1 = std::min(s1, bestT);
        if (s0 > s1) return;

        float t = s0;
        for (int i = 0; i < 48; ++i) {
            Vec3 p = lr.at(t);
            float d = sdf(p);
            if (d < 2e-4f) {
                if (t < bestT) {
                    bestT = t;
                    bestPos = p;
                    bestN = calcGrad(p, sdf);
                    bestPart = tag;
                }
                return;
            }
            t += std::max(d, 0.002f);
            if (t > s1) return;
        }
    };

    marchSubpart(BottleDims::R_BODY + 0.005f, -0.005f, BottleDims::Y_GLASS_TOP + 0.005f, bottleBodySDF, BP_LABEL);
    if (bestPart == BP_LABEL) {
        if (bestPos.y < BottleDims::Y_GLASS_BASE_TOP) {
            bestPart = BP_GLASS_BASE;
        } else if (bestPos.y > BottleDims::Y_LABEL_TOP) {
            bestPart = BP_GLASS_TOP;
        } else {
            float r = std::sqrt(bestPos.x * bestPos.x + bestPos.z * bestPos.z);
            if (r < BottleDims::R_BODY - 0.052f) {
                bestPart = (bestPos.y > 1.5f) ? BP_GLASS_TOP : BP_GLASS_BASE;
            }
        }
    }

    marchSubpart(BottleDims::R_CAP + 0.005f, BottleDims::Y_GLASS_TOP - 0.005f, BottleDims::Y_CAP_TOP + 0.005f, bottleCapSDF, BP_CAP);
    marchSubpart(BottleDims::R_BULB_COLLAR + 0.005f, BottleDims::Y_CAP_TOP - 0.005f, BottleDims::Y_TOTAL + 0.005f, bottleBulbSDF, BP_BULB);

    if (bestPart == BP_NONE) return false;

    out.hit = true;
    out.tLocal = bestT;
    out.tWorld = bestT * xf.scale;
    out.localPos = bestPos;
    out.localNormal = bestN;
    out.worldPos = xf.pointToWorld(bestPos);
    out.worldNormal = normalize(xf.dirToWorld(bestN));
    out.part = bestPart;
    return true;
}

inline bool bottleOccluded(const Ray& worldRay, const BottleTransform& xf, float tMinWorld, float tMaxWorld) {
    BottleHit h;
    return intersectBottle(worldRay, xf, tMinWorld, tMaxWorld, h);
}

inline Vec3 sampleBottleLabel(const LabelTexture& tex, const Vec3& localPos, float& outFoilMask) {
    float theta = std::atan2(localPos.x, localPos.z);
    float u = theta / TWO_PI + 0.5f;
    float v = (BottleDims::Y_LABEL_TOP - localPos.y) / (BottleDims::Y_LABEL_TOP - BottleDims::Y_GLASS_BASE_TOP);
    Vec3 col = tex.sample(u, v);

    outFoilMask = 0.0f;
    if (u > 0.30f && u < 0.53f && v > 0.07f && v < 0.25f) {
        float cMax = std::max(col.x, std::max(col.y, col.z));
        float cMin = std::min(col.x, std::min(col.y, col.z));
        float sat = cMax > 1e-4f ? (cMax - cMin) / cMax : 0.0f;
        float lum = luma(col);
        if (sat < 0.14f && lum > 0.18f && lum < 0.65f) {
            outFoilMask = smoothstep(0.14f, 0.05f, sat);
        }
    }
    return col;
}

// Studio softbox highlights strictly at the EXTREME LEFT EDGE (outside x=367 "EcoBe" text!)
// and FAR RIGHT EDGE (beyond splash drawing) so the entire "EcoBe" word stays crisp silver-grey like product.jpg!
inline Vec3 evaluateStudioGlassStrip(const Vec3& localNormal, const Vec3& localView) {
    Vec3 R = reflect(-localView, localNormal);
    float az = std::atan2(R.x, R.z);
    // Razor-narrow highlight at EXTREME left glass edge (x=338..354 => theta ~ -72 deg => az ~ -2.50, completely left of "E"!)
    float leftEdgeStrip = std::exp(-std::pow((az + 2.50f) / 0.11f, 2.0f)) * smoothstep(-0.75f, -0.10f, R.y) * smoothstep(0.85f, 0.15f, R.y);
    // Clean narrow vertical highlight on FAR right edge (x=642..658 => theta ~ +68 deg => az ~ +2.36, beyond splash line art!)
    float rightEdgeStrip = std::exp(-std::pow((az - 2.36f) / 0.13f, 2.0f)) * smoothstep(-0.75f, -0.10f, R.y) * smoothstep(0.85f, 0.15f, R.y);
    return Vec3(1.50f, 1.54f, 1.58f) * (leftEdgeStrip * 0.85f) + Vec3(1.42f, 1.48f, 1.55f) * (rightEdgeStrip * 0.78f);
}

// CRYSTAL-CLEAR BRIGHT OPTICAL GLASS for shoulder & thick glass base (matching assets/product.jpg!):
// Mostly bright white/transparent dielectric glass with thin crisp fine dark internal refraction lines — NEVER flat grey!
template <typename EnvFn, typename TransmitFn>
inline Vec3 shadeBottleClearGlass(
    const BottleHit& hit,
    const Ray& worldRay,
    const BottleTransform& xf,
    const LabelTexture& labelTex,
    const Vec3& lightDir,
    const Vec3& lightCol,
    float ambientIOR,
    EnvFn sampleEnv,
    TransmitFn sampleTransmit
) {
    (void)labelTex;
    Vec3 V = -worldRay.d;
    Vec3 N = hit.worldNormal;
    if (dot(N, V) < 0.0f) N = -N;
    float NoV = saturate(dot(N, V));

    float eta = ambientIOR / BottleDims::GLASS_IOR;
    float f0 = (BottleDims::GLASS_IOR - ambientIOR) / (BottleDims::GLASS_IOR + ambientIOR);
    f0 = f0 * f0;
    float fresnel = fresnelSchlick(NoV, std::max(0.042f, f0));

    Vec3 R = reflect(worldRay.d, N);
    Vec3 reflCol = sampleEnv(R);
    Vec3 lV = normalize(xf.rot.mulT(V));
    Vec3 stripGlow = evaluateStudioGlassStrip(hit.localNormal, lV);

    // Two-surface optical refraction
    Ray lr = xf.toLocal(worldRay);
    Vec3 lN = hit.localNormal;
    if (dot(lN, lr.d) > 0.0f) lN = -lN;

    Vec3 refrDirLocal;
    Vec3 refrCol;
    bool ok = refract(lr.d, lN, eta, refrDirLocal);
    if (!ok) {
        refrCol = reflCol;
    } else {
        refrDirLocal = normalize(refrDirLocal);
        Vec3 startP = hit.localPos + refrDirLocal * 0.012f;

        float t0 = 0.0f, t1 = 0.0f;
        float pathLen = 0.45f;
        Vec3 exitP = startP + refrDirLocal * 0.45f;
        Vec3 exitDirLocal = refrDirLocal;

        if (intersectAxisCylinderInterval(Ray(startP, refrDirLocal), BottleDims::R_BODY, 0.0f, BottleDims::Y_GLASS_TOP, t0, t1)) {
            pathLen = std::max(0.04f, t1);
            exitP = startP + refrDirLocal * pathLen;
            Vec3 exitN = normalize(Vec3(exitP.x, 0.0f, exitP.z));
            if (exitP.y >= BottleDims::Y_GLASS_TOP - 0.025f) exitN = Vec3(0.0f, 1.0f, 0.0f);
            else if (exitP.y <= 0.025f) exitN = Vec3(0.0f, -1.0f, 0.0f);

            Vec3 outD;
            if (refract(refrDirLocal, -exitN, 1.0f / eta, outD)) {
                exitDirLocal = normalize(outD);
            } else {
                exitDirLocal = reflect(refrDirLocal, -exitN);
            }
        }

        Ray exitWorldRay(xf.pointToWorld(exitP) + xf.dirToWorld(exitDirLocal) * 0.015f,
                         normalize(xf.dirToWorld(exitDirLocal)));
        refrCol = sampleTransmit(exitWorldRay);

        // In air (Act 4 / above-water Act 3): optical glass transmits & internally bounces bright clean white studio light,
        // so shoulder and base read as BRIGHT CLEAR WHITE-CRYSTAL GLASS like product.jpg (NOT flat grey bands!).
        if (ambientIOR < 1.1f) {
            Vec3 crystalWhite(0.92f, 0.96f, 0.99f);
            refrCol = lerp(refrCol, crystalWhite, 0.56f);
        } else {
            // Underwater (Act 3): crisp bright crystal glass transmitting luminous aqua water
            refrCol = lerp(refrCol, Vec3(0.68f, 0.90f, 0.98f), 0.30f);
        }

        float absX = std::fabs(hit.localPos.x);
        // Razor-thin vertical outer-wall optical refraction lines ONLY in the outer 5% glass wall thickness (like product.jpg!)
        float outerGlassLine = std::exp(-std::pow((absX - 0.945f) / 0.022f, 2.0f));
        float extremeRim = smoothstep(0.965f, 0.998f, absX);

        if (hit.part == BP_GLASS_BASE) {
            // Thick clear glass base matching assets/product.jpg (y=838..893):
            // Bright luminous clear glass center + crisp thin curved bottom dark refraction line + pale-blue meniscus reflection!
            float serumBounce = smoothstep(0.22f, 0.338f, hit.localPos.y);
            refrCol = lerp(refrCol, Vec3(0.68f, 0.88f, 0.98f), serumBounce * 0.24f);

            // Bright sparkling thick-glass internal bottom lens band
            float brightCore = std::exp(-std::pow((hit.localPos.y - 0.18f) / 0.08f, 2.0f));
            refrCol += Vec3(0.14f, 0.16f, 0.18f) * brightCore;

            // Fine crisp thin dark horizontal optical refraction line near base curve (like photo!)
            float fineFloorLine = std::exp(-std::pow((hit.localPos.y - 0.065f) / 0.016f, 2.0f)) * smoothstep(0.95f, 0.72f, absX);
            float fineBottomEdge = smoothstep(0.022f, 0.004f, hit.localPos.y);
            float darkLines = saturate(0.55f * outerGlassLine + 0.40f * extremeRim + 0.38f * fineFloorLine + 0.25f * fineBottomEdge);
            refrCol *= (1.0f - darkLines);
        }

        if (hit.part == BP_GLASS_TOP) {
            // Clear glass shoulder matching assets/product.jpg (y=422..460):
            // Bright clean transparent upper glass with fine crisp shoulder refraction line & faint clear pipette stem!
            float fineShoulderLine = std::exp(-std::pow((hit.localPos.y - (BottleDims::Y_GLASS_TOP - 0.042f)) / 0.014f, 2.0f));
            float fineTopRim = smoothstep(BottleDims::Y_GLASS_TOP - 0.018f, BottleDims::Y_GLASS_TOP - 0.003f, hit.localPos.y);
            // Bright crisp top shoulder specular lip
            float brightShoulder = std::exp(-std::pow((hit.localPos.y - (BottleDims::Y_GLASS_TOP - 0.11f)) / 0.055f, 2.0f));
            refrCol += Vec3(0.12f, 0.14f, 0.16f) * brightShoulder;

            // Subtle fine vertical double-edge refraction lines on left/right shoulder corners (exact photo detail!)
            float innerCornerLine = std::exp(-std::pow((absX - 0.855f) / 0.018f, 2.0f)) * smoothstep(BottleDims::Y_LABEL_TOP + 0.02f, BottleDims::Y_GLASS_TOP - 0.03f, hit.localPos.y);
            float darkLines = saturate(0.58f * outerGlassLine + 0.35f * extremeRim + 0.36f * fineShoulderLine + 0.22f * fineTopRim + 0.30f * innerCornerLine);
            refrCol *= (1.0f - darkLines);

            // Delicate clear glass pipette tube centered inside shoulder
            float pt0 = 0.0f, pt1 = 0.0f;
            if (intersectAxisCylinderInterval(Ray(startP, refrDirLocal), 0.105f, BottleDims::Y_LABEL_TOP, BottleDims::Y_GLASS_TOP, pt0, pt1)) {
                float pipEdge = smoothstep(0.04f, 0.10f, std::fabs(hit.localPos.x));
                refrCol *= (1.0f - 0.16f * pipEdge);
            }
            // Delicate light-blue serum top meniscus shimmer
            float meniscus = smoothstep(BottleDims::Y_LABEL_TOP + 0.05f, BottleDims::Y_LABEL_TOP, hit.localPos.y);
            refrCol = lerp(refrCol, Vec3(0.66f, 0.88f, 0.98f), meniscus * 0.22f);
        }

        // Ultra-clear glass transmission (practically colorless crystal)
        Vec3 glassAtten(std::exp(-0.018f * pathLen), std::exp(-0.008f * pathLen), std::exp(-0.004f * pathLen));
        refrCol *= glassAtten;
    }

    Vec3 H = normalize(lightDir + V);
    float spec = std::pow(saturate(dot(N, H)), 200.0f) * 1.35f;

    // Restrained reflection over glass face so bright crystal transparency dominates (not grey reflection!)
    Vec3 col = lerp(refrCol, reflCol * 1.06f, saturate(fresnel * 0.55f));
    col += stripGlow * (0.45f + 0.50f * fresnel) + lightCol * spec;
    return col;
}

template <typename EnvFn, typename TransmitFn>
inline Vec3 shadeBottleSurface(
    const BottleHit& hit,
    const Ray& worldRay,
    const BottleTransform& xf,
    const LabelTexture& labelTex,
    const Vec3& lightDir,
    const Vec3& lightCol,
    const Vec3& ambientCol,
    float shadowVis,
    float ao,
    float causticBoost,
    float ambientIOR,
    EnvFn sampleEnv,
    TransmitFn sampleTransmit
) {
    if (hit.part == BP_GLASS_BASE || hit.part == BP_GLASS_TOP) {
        return shadeBottleClearGlass(hit, worldRay, xf, labelTex, lightDir, lightCol, ambientIOR, sampleEnv, sampleTransmit);
    }

    Vec3 V = -worldRay.d;
    Vec3 N = hit.worldNormal;
    if (dot(N, V) < 0.0f) N = -N;
    float NoV = saturate(dot(N, V));
    float NoL = saturate(dot(N, lightDir));
    Vec3 lV = normalize(xf.rot.mulT(V));

    if (hit.part == BP_LABEL) {
        float foilMask = 0.0f;
        Vec3 texCol = sampleBottleLabel(labelTex, hit.localPos, foilMask);

        Vec3 keyL = normalize(lightDir);
        Vec3 rimL = normalize(Vec3(0.75f, 0.15f, 0.64f));
        float keyDiff = saturate((dot(N, keyL) + 0.48f) / 1.48f);
        float rimDiff = saturate((dot(N, rimL) + 0.35f) / 1.35f);

        float limbCurve = lerpf(0.80f, 1.03f, std::pow(NoV, 0.30f));
        float illum = (0.52f + 0.42f * keyDiff * lerpf(0.74f, 1.0f, shadowVis) + 0.14f * rimDiff) * limbCurve;
        illum = clampf(illum, 0.70f, 1.06f) * lerpf(0.88f, 1.0f, ao);

        // Preserve vivid baby sky-blue chroma of product.jpg without altering black ink or silver EcoBe
        float satBoost = smoothstep(0.06f, 0.24f, texCol.z - texCol.x);
        Vec3 vividLabel(
            texCol.x * lerpf(1.0f, 0.89f, satBoost),
            texCol.y * lerpf(1.0f, 0.99f, satBoost),
            texCol.z * lerpf(1.0f, 1.05f, satBoost)
        );

        Vec3 col = vividLabel * illum;

        if (ambientIOR > 1.1f) {
            col *= Vec3(0.86f, 0.97f, 1.04f);
            if (causticBoost > 0.001f) {
                col += vividLabel * Vec3(0.32f, 0.72f, 0.96f) * (causticBoost * 0.22f * (0.35f + 0.65f * NoL));
            }
        }

        // Crisp silver-grey metallic foil sheen on "EcoBe" matching assets/product.jpg (never washed out!)
        if (foilMask > 0.01f) {
            Vec3 H = normalize(keyL + V);
            float foilSpec = std::pow(saturate(dot(N, H)), 56.0f);
            col += Vec3(0.42f, 0.46f, 0.50f) * (foilMask * (0.10f * foilSpec));
        }

        // Extreme outer-edge softbox highlights (completely outside "EcoBe" & splash artwork!)
        Vec3 stripGlow = evaluateStudioGlassStrip(hit.localNormal, lV);
        float fresnel = fresnelSchlick(NoV, 0.018f);
        Vec3 edgeRefl = lerp(sampleEnv(reflect(worldRay.d, N)), Vec3(0.20f, 0.42f, 0.58f), smoothstep(0.35f, 0.08f, NoV) * 0.48f);
        col = lerp(col, edgeRefl, saturate(fresnel * 0.24f));
        col += stripGlow * 0.18f;

        float topSeam = smoothstep(BottleDims::Y_LABEL_TOP - 0.018f, BottleDims::Y_LABEL_TOP, hit.localPos.y);
        float botSeam = smoothstep(BottleDims::Y_GLASS_BASE_TOP + 0.018f, BottleDims::Y_GLASS_BASE_TOP, hit.localPos.y);
        col *= 1.0f - 0.10f * std::max(topSeam, botSeam);
        return col;
    }

    if (hit.part == BP_CAP) {
        // Pure clean studio WHITE satin plastic cap (matching product.jpg!) with delicate cool-side contour
        Vec3 albedo(0.985f, 0.988f, 0.992f);
        float keyL = saturate(dot(N, lightDir));
        float wrapL = saturate((dot(N, lightDir) + 0.42f) / 1.42f);
        float rightFill = saturate((dot(N, normalize(Vec3(0.80f, 0.25f, 0.54f))) + 0.30f) / 1.30f);
        // Gentle edge shading so cap stays crisp pure WHITE rather than light grey!
        float cylEdge = lerpf(0.84f, 1.02f, std::pow(NoV, 0.24f));

        float seamBot = smoothstep(BottleDims::Y_GLASS_TOP + 0.042f, BottleDims::Y_GLASS_TOP, hit.localPos.y);
        float rCap = std::sqrt(hit.localPos.x * hit.localPos.x + hit.localPos.z * hit.localPos.z);
        float seamTop = smoothstep(BottleDims::Y_CAP_TOP - 0.028f, BottleDims::Y_CAP_TOP, hit.localPos.y)
                      * smoothstep(BottleDims::R_BULB_COLLAR + 0.08f, BottleDims::R_BULB_COLLAR - 0.02f, rCap);
        float localAO = ao * (1.0f - 0.36f * seamBot) * (1.0f - 0.22f * seamTop);

        Vec3 shaded = albedo * (ambientCol * 0.54f + lightCol * (0.48f * wrapL * lerpf(0.70f, 1.0f, shadowVis))
                               + Vec3(0.82f, 0.90f, 0.96f) * (0.14f * rightFill)) * localAO * cylEdge;
        if (ambientIOR > 1.1f) {
            shaded *= Vec3(0.82f, 0.95f, 1.03f);
            if (causticBoost > 0.001f) {
                shaded += Vec3(0.45f, 0.82f, 1.0f) * (causticBoost * 0.20f * (0.3f + 0.7f * keyL));
            }
        }
        // Subtle satin plastic highlight (distinct from matte rubber bulb!)
        Vec3 H = normalize(lightDir + V);
        float spec = std::pow(saturate(dot(N, H)), 64.0f) * 0.24f;
        return shaded + lightCol * spec;
    }

    // BP_BULB: Soft matte velvety pure-white silicone rubber dropper bulb
    {
        Vec3 albedo(0.990f, 0.992f, 0.995f);
        float wrapL = saturate((dot(N, lightDir) + 0.48f) / 1.48f);
        float rightFill = saturate((dot(N, normalize(Vec3(0.78f, 0.35f, 0.50f))) + 0.32f) / 1.32f);
        float cylEdge = lerpf(0.86f, 1.02f, std::pow(NoV, 0.26f));
        float neckAO = smoothstep(BottleDims::Y_CAP_TOP + 0.14f, BottleDims::Y_CAP_TOP, hit.localPos.y);
        float localAO = ao * (1.0f - 0.24f * neckAO);

        Vec3 shaded = albedo * (ambientCol * 0.56f + lightCol * (0.46f * wrapL * lerpf(0.72f, 1.0f, shadowVis))
                               + Vec3(0.84f, 0.91f, 0.96f) * (0.14f * rightFill)) * localAO * cylEdge;
        if (ambientIOR > 1.1f) {
            shaded *= Vec3(0.84f, 0.95f, 1.03f);
        }
        // Soft velvety diffuse-like silicone sheen (broader, softer than satin cap!)
        Vec3 H = normalize(lightDir + V);
        float spec = std::pow(saturate(dot(N, H)), 12.0f) * 0.09f;
        return shaded + lightCol * spec;
    }
}
