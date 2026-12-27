#pragma once

#include "math_utils.h"
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>

struct OverlaySprite {
    uint32_t w = 0, h = 0;
    int32_t posX = 0, posY = 0; // placement in 1080x1920 reference frame
    std::vector<uint8_t> rgba;

    bool load(const std::string& path) {
        FILE* f = std::fopen(path.c_str(), "rb");
        if (!f) return false;
        if (std::fread(&w, sizeof(uint32_t), 1, f) != 1 ||
            std::fread(&h, sizeof(uint32_t), 1, f) != 1 ||
            std::fread(&posX, sizeof(int32_t), 1, f) != 1 ||
            std::fread(&posY, sizeof(int32_t), 1, f) != 1) {
            std::fclose(f);
            return false;
        }
        rgba.resize(size_t(w) * size_t(h) * 4);
        if (std::fread(rgba.data(), 1, rgba.size(), f) != rgba.size()) {
            std::fclose(f);
            return false;
        }
        std::fclose(f);
        return true;
    }

    void sample(float u, float v, float& r, float& g, float& b, float& a) const {
        if (w == 0 || h == 0) { r = g = b = a = 0.0f; return; }
        float fx = u * float(w) - 0.5f;
        float fy = v * float(h) - 0.5f;
        int x0 = int(std::floor(fx));
        int y0 = int(std::floor(fy));
        float tx = fx - float(x0);
        float ty = fy - float(y0);
        auto getPix = [&](int x, int y, float out[4]) {
            if (x < 0 || x >= int(w) || y < 0 || y >= int(h)) {
                out[0] = out[1] = out[2] = out[3] = 0.0f;
                return;
            }
            const uint8_t* p = &rgba[(size_t(y) * w + size_t(x)) * 4];
            float alpha = p[3] * (1.0f / 255.0f);
            out[0] = (p[0] * (1.0f / 255.0f)) * alpha;
            out[1] = (p[1] * (1.0f / 255.0f)) * alpha;
            out[2] = (p[2] * (1.0f / 255.0f)) * alpha;
            out[3] = alpha;
        };
        float c00[4], c10[4], c01[4], c11[4];
        getPix(x0, y0, c00);
        getPix(x0 + 1, y0, c10);
        getPix(x0, y0 + 1, c01);
        getPix(x0 + 1, y0 + 1, c11);
        float w00 = (1.0f - tx) * (1.0f - ty);
        float w10 = tx * (1.0f - ty);
        float w01 = (1.0f - tx) * ty;
        float w11 = tx * ty;
        r = c00[0] * w00 + c10[0] * w10 + c01[0] * w01 + c11[0] * w11;
        g = c00[1] * w00 + c10[1] * w10 + c01[1] * w01 + c11[1] * w11;
        b = c00[2] * w00 + c10[2] * w10 + c01[2] * w01 + c11[2] * w11;
        a = c00[3] * w00 + c10[3] * w10 + c01[3] * w01 + c11[3] * w11;
    }
};

struct OverlayBank {
    OverlaySprite logo;
    OverlaySprite textAct1;
    OverlaySprite textNum[8];
    OverlaySprite textKatman;
    OverlaySprite textHyaluronic;
    OverlaySprite textAct3;
    OverlaySprite textAct4Prod;
    OverlaySprite textAct4Tag;

    bool loadAll(const std::string& dir) {
        bool ok = true;
        ok &= logo.load(dir + "/logo.bin");
        ok &= textAct1.load(dir + "/text_act1.bin");
        for (int i = 0; i < 8; ++i) {
            ok &= textNum[i].load(dir + "/text_num_" + std::to_string(i + 1) + ".bin");
        }
        ok &= textKatman.load(dir + "/text_katman.bin");
        ok &= textHyaluronic.load(dir + "/text_hyaluronic.bin");
        ok &= textAct3.load(dir + "/text_act3.bin");
        ok &= textAct4Prod.load(dir + "/text_act4_prod.bin");
        ok &= textAct4Tag.load(dir + "/text_act4_tag.bin");
        return ok;
    }
};

inline void gaussianBlurSep(std::vector<Vec3>& img, int w, int h, int radius, float sigma) {
    if (w <= 0 || h <= 0 || radius <= 0) return;
    std::vector<float> kern(size_t(radius) * 2 + 1);
    float sum = 0.0f;
    float inv2s2 = 1.0f / (2.0f * sigma * sigma);
    for (int i = -radius; i <= radius; ++i) {
        float val = std::exp(-float(i * i) * inv2s2);
        kern[size_t(i + radius)] = val;
        sum += val;
    }
    for (float& k : kern) k /= sum;

    std::vector<Vec3> tmp(size_t(w) * size_t(h), Vec3(0.0f));
    for (int y = 0; y < h; ++y) {
        const Vec3* rowIn = &img[size_t(y) * w];
        Vec3* rowOut = &tmp[size_t(y) * w];
        for (int x = 0; x < w; ++x) {
            Vec3 acc(0.0f);
            for (int k = -radius; k <= radius; ++k) {
                int sx = std::max(0, std::min(w - 1, x + k));
                acc += rowIn[sx] * kern[size_t(k + radius)];
            }
            rowOut[x] = acc;
        }
    }
    for (int y = 0; y < h; ++y) {
        Vec3* rowOut = &img[size_t(y) * w];
        for (int x = 0; x < w; ++x) {
            Vec3 acc(0.0f);
            for (int k = -radius; k <= radius; ++k) {
                int sy = std::max(0, std::min(h - 1, y + k));
                acc += tmp[size_t(sy) * w + x] * kern[size_t(k + radius)];
            }
            rowOut[x] = acc;
        }
    }
}

inline void downsample2x(const std::vector<Vec3>& src, int sw, int sh,
                         std::vector<Vec3>& dst, int& dw, int& dh) {
    dw = std::max(1, sw / 2);
    dh = std::max(1, sh / 2);
    dst.assign(size_t(dw) * size_t(dh), Vec3(0.0f));
    for (int y = 0; y < dh; ++y) {
        int y0 = std::min(sh - 1, y * 2);
        int y1 = std::min(sh - 1, y * 2 + 1);
        for (int x = 0; x < dw; ++x) {
            int x0 = std::min(sw - 1, x * 2);
            int x1 = std::min(sw - 1, x * 2 + 1);
            dst[size_t(y) * dw + x] = (
                src[size_t(y0) * sw + x0] +
                src[size_t(y0) * sw + x1] +
                src[size_t(y1) * sw + x0] +
                src[size_t(y1) * sw + x1]
            ) * 0.25f;
        }
    }
}

inline void upsampleAdd(const std::vector<Vec3>& src, int sw, int sh,
                        std::vector<Vec3>& dst, int dw, int dh, float weight) {
    float sxScale = float(sw) / float(dw);
    float syScale = float(sh) / float(dh);
    for (int y = 0; y < dh; ++y) {
        float fy = (float(y) + 0.5f) * syScale - 0.5f;
        int y0 = std::max(0, std::min(sh - 1, int(std::floor(fy))));
        int y1 = std::min(sh - 1, y0 + 1);
        float ty = clampf(fy - float(y0), 0.0f, 1.0f);
        for (int x = 0; x < dw; ++x) {
            float fx = (float(x) + 0.5f) * sxScale - 0.5f;
            int x0 = std::max(0, std::min(sw - 1, int(std::floor(fx))));
            int x1 = std::min(sw - 1, x0 + 1);
            float tx = clampf(fx - float(x0), 0.0f, 1.0f);
            Vec3 c0 = lerp(src[size_t(y0) * sw + x0], src[size_t(y0) * sw + x1], tx);
            Vec3 c1 = lerp(src[size_t(y1) * sw + x0], src[size_t(y1) * sw + x1], tx);
            dst[size_t(y) * dw + x] += lerp(c0, c1, ty) * weight;
        }
    }
}

// Restrained, surgical HDR Bloom (tight threshold & soft knee -> ZERO milky veil on normal surfaces!)
inline void applyHDRBloom(std::vector<Vec3>& hdr, int w, int h, float threshold, float strength) {
    if (strength <= 0.001f || w < 8 || h < 8) return;

    int w1 = std::max(1, w / 2), h1 = std::max(1, h / 2);
    std::vector<Vec3> mip1(size_t(w1) * size_t(h1), Vec3(0.0f));
    float knee = 0.12f;

    auto extractBright = [&](const Vec3& c) -> Vec3 {
        Vec3 cl = clampVec(c, 0.0f, 12.0f);
        float br = std::max(cl.x, std::max(cl.y, cl.z));
        if (br <= threshold - knee) return Vec3(0.0f);
        float soft = clampf(br - threshold + knee, 0.0f, 2.0f * knee);
        soft = (soft * soft) / (4.0f * knee + 1e-5f);
        float contrib = std::max(soft, br - threshold) / std::max(br, 1e-5f);
        return cl * contrib;
    };

    for (int y = 0; y < h1; ++y) {
        int y0 = std::min(h - 1, y * 2);
        int y1 = std::min(h - 1, y * 2 + 1);
        for (int x = 0; x < w1; ++x) {
            int x0 = std::min(w - 1, x * 2);
            int x1 = std::min(w - 1, x * 2 + 1);
            mip1[size_t(y) * w1 + x] = (
                extractBright(hdr[size_t(y0) * w + x0]) +
                extractBright(hdr[size_t(y0) * w + x1]) +
                extractBright(hdr[size_t(y1) * w + x0]) +
                extractBright(hdr[size_t(y1) * w + x1])
            ) * 0.25f;
        }
    }

    gaussianBlurSep(mip1, w1, h1, 3, 1.6f);

    int w2, h2, w3, h3;
    std::vector<Vec3> mip2, mip3;
    downsample2x(mip1, w1, h1, mip2, w2, h2);
    gaussianBlurSep(mip2, w2, h2, 4, 2.0f);

    downsample2x(mip2, w2, h2, mip3, w3, h3);
    gaussianBlurSep(mip3, w3, h3, 4, 2.2f);

    upsampleAdd(mip3, w3, h3, mip2, w2, h2, 0.55f);
    upsampleAdd(mip2, w2, h2, mip1, w1, h1, 0.65f);
    upsampleAdd(mip1, w1, h1, hdr, w, h, strength);
}

// Refined shallow-DoF bokeh blur for Act 4 background trees:
// Soft & photographic while keeping trunks, canopies & leafy texture unmistakably recognizable as green trees!
inline void applySoftTreeBokeh(std::vector<Vec3>& bg, int w, int h, float radiusScale) {
    int r1 = std::max(2, int(std::round(4.5f * radiusScale)));
    int r2 = std::max(2, int(std::round(6.5f * radiusScale)));
    gaussianBlurSep(bg, w, h, r1, float(r1) * 0.45f);
    gaussianBlurSep(bg, w, h, r2, float(r2) * 0.45f);
}

// Depth-aware bilateral upsample for quarter-res volumetric lighting
inline void addVolumetricHalfRes(
    std::vector<Vec3>& hdr,
    const std::vector<float>& fullDepth,
    int w, int h,
    const std::vector<Vec3>& halfVol,
    const std::vector<float>& halfDepth,
    int hw, int hh
) {
    float sx = float(hw) / float(w);
    float sy = float(hh) / float(h);
    for (int y = 0; y < h; ++y) {
        float fy = (float(y) + 0.5f) * sy - 0.5f;
        int y0 = std::max(0, std::min(hh - 1, int(std::floor(fy))));
        int y1 = std::min(hh - 1, y0 + 1);
        float ty = clampf(fy - float(y0), 0.0f, 1.0f);
        for (int x = 0; x < w; ++x) {
            float fx = (float(x) + 0.5f) * sx - 0.5f;
            int x0 = std::max(0, std::min(hw - 1, int(std::floor(fx))));
            int x1 = std::min(hw - 1, x0 + 1);
            float tx = clampf(fx - float(x0), 0.0f, 1.0f);

            float dz = fullDepth[size_t(y) * w + x];
            auto sampleTap = [&](int hx, int hy, float bw, Vec3& acc, float& wSum) {
                size_t idx = size_t(hy) * hw + hx;
                float diff = std::fabs(dz - halfDepth[idx]);
                float dw = std::exp(-diff * 0.55f);
                float ww = bw * (0.12f + 0.88f * dw);
                acc += halfVol[idx] * ww;
                wSum += ww;
            };
            Vec3 acc(0.0f);
            float wSum = 0.0f;
            sampleTap(x0, y0, (1.0f - tx) * (1.0f - ty), acc, wSum);
            sampleTap(x1, y0, tx * (1.0f - ty), acc, wSum);
            sampleTap(x0, y1, (1.0f - tx) * ty, acc, wSum);
            sampleTap(x1, y1, tx * ty, acc, wSum);
            if (wSum > 1e-6f) {
                hdr[size_t(y) * w + x] += acc / wSum;
            }
        }
    }
}

// Crisp high-contrast tone mapper with clean black point, clean pure whites,
// and ZERO pastel desaturation on the light-blue EcoBe label!
inline Vec3 toneMapCleanFilmic(Vec3 c) {
    c = clampVec(c, 0.0f, 30.0f);
    // Gentle black-point contrast toe in linear space (kills milky haze while keeping blacks deep)
    constexpr float startComp = 0.86f;
    float peak = std::max(c.x, std::max(c.y, c.z));
    if (peak <= 1e-6f) return Vec3(0.0f);

    if (peak > startComp) {
        constexpr float d = 1.0f - startComp; // 0.14
        float newPeak = 1.0f - (d * d) / (peak + d - startComp);
        c *= (newPeak / peak);
        // Only gently desaturate extreme HDR sparks (> 1.4), NEVER pastel packaging (< 1.0)!
        if (peak > 1.35f) {
            float g = 1.0f - 1.0f / (0.14f * (peak - 1.35f) + 1.0f);
            c = lerp(c, Vec3(newPeak), g * 0.75f);
        }
    }
    return clampVec(c, 0.0f, 1.0f);
}

inline void compositeOverlay(
    std::vector<Vec3>& srgbImg, int w, int h,
    const OverlaySprite& sp,
    float opacity,
    float yShiftRefPx = 0.0f,
    float scaleAroundCenter = 1.0f
) {
    if (opacity <= 0.002f || sp.w == 0 || sp.h == 0) return;
    float sx = float(w) / 1080.0f;
    float sy = float(h) / 1920.0f;

    float refCx = float(sp.posX) + float(sp.w) * 0.5f;
    float refCy = float(sp.posY) + float(sp.h) * 0.5f + yShiftRefPx;
    float refW = float(sp.w) * scaleAroundCenter;
    float refH = float(sp.h) * scaleAroundCenter;

    float dstX0 = (refCx - refW * 0.5f) * sx;
    float dstY0 = (refCy - refH * 0.5f) * sy;
    float dstX1 = (refCx + refW * 0.5f) * sx;
    float dstY1 = (refCy + refH * 0.5f) * sy;

    int ix0 = std::max(0, int(std::floor(dstX0)));
    int iy0 = std::max(0, int(std::floor(dstY0)));
    int ix1 = std::min(w - 1, int(std::ceil(dstX1)));
    int iy1 = std::min(h - 1, int(std::ceil(dstY1)));

    float invDstW = 1.0f / std::max(1e-4f, dstX1 - dstX0);
    float invDstH = 1.0f / std::max(1e-4f, dstY1 - dstY0);

    for (int y = iy0; y <= iy1; ++y) {
        float v = (float(y) + 0.5f - dstY0) * invDstH;
        if (v < 0.0f || v > 1.0f) continue;
        for (int x = ix0; x <= ix1; ++x) {
            float u = (float(x) + 0.5f - dstX0) * invDstW;
            if (u < 0.0f || u > 1.0f) continue;
            float pr, pg, pb, pa;
            sp.sample(u, v, pr, pg, pb, pa);
            float a = pa * opacity;
            if (a <= 1e-4f) continue;
            Vec3& dst = srgbImg[size_t(y) * w + x];
            dst.x = dst.x * (1.0f - a) + pr * opacity;
            dst.y = dst.y * (1.0f - a) + pg * opacity;
            dst.z = dst.z * (1.0f - a) + pb * opacity;
        }
    }
}

inline void finalizeAndComposite(
    const std::vector<Vec3>& hdr,
    int w, int h,
    float t,
    const OverlayBank& overlays,
    std::vector<uint8_t>& outRgb24
) {
    std::vector<Vec3> srgb(size_t(w) * size_t(h));
    for (size_t i = 0; i < srgb.size(); ++i) {
        Vec3 tm = toneMapCleanFilmic(hdr[i]);
        srgb[i] = linearToSrgb(tm);
    }

    // --- Act 1 (0.1 - 1.8 s): "Cildin susadı mı?" ---
    if (t >= 0.08f && t <= 1.85f) {
        float fadeIn = smootherstep(0.10f, 0.42f, t);
        float fadeOut = 1.0f - smootherstep(1.42f, 1.80f, t);
        float alpha = fadeIn * fadeOut;
        float driftY = (1.0f - fadeIn) * 12.0f - (1.0f - fadeOut) * 6.0f;
        compositeOverlay(srgb, w, h, overlays.textAct1, alpha, driftY, 1.0f);
    }

    // --- Act 2 (6.65 + 0.68*i s, i=0..7): Counter 1..8 + "katman" + at 8th "Hiyalüronik Asit" ---
    if (t >= 6.60f && t <= 12.68f) {
        float masterOut = 1.0f - smootherstep(12.22f, 12.62f, t);
        int curLayer = -1;
        for (int i = 0; i < 8; ++i) {
            if (t >= 6.65f + 0.68f * float(i)) curLayer = i;
        }
        if (curLayer >= 0) {
            float tHit = 6.65f + 0.68f * float(curLayer);
            float dt = t - tHit;
            float popIn = smootherstep(0.0f, 0.14f, dt);
            float scalePop = lerpf(0.92f, 1.0f, popIn);
            float driftPop = (1.0f - popIn) * 10.0f;

            if (curLayer > 0 && dt < 0.11f) {
                float prevFade = (1.0f - smootherstep(0.0f, 0.09f, dt)) * masterOut;
                compositeOverlay(srgb, w, h, overlays.textNum[curLayer - 1], prevFade, -dt * 55.0f, 1.0f);
            }
            compositeOverlay(srgb, w, h, overlays.textNum[curLayer], popIn * masterOut, driftPop, scalePop);

            float katIn = smootherstep(6.65f, 6.90f, t);
            compositeOverlay(srgb, w, h, overlays.textKatman, katIn * masterOut, (1.0f - katIn) * 8.0f, 1.0f);

            if (t >= 11.41f) {
                float hyaIn = smootherstep(11.41f, 11.74f, t);
                compositeOverlay(srgb, w, h, overlays.textHyaluronic, hyaIn * masterOut, (1.0f - hyaIn) * 14.0f, 1.0f);
            }
        }
    }

    // --- Act 3 (14.55 - 18.1 s): "Derinlemesine nem." ---
    if (t >= 14.52f && t <= 18.15f) {
        float fadeIn = smootherstep(14.55f, 14.95f, t);
        float fadeOut = 1.0f - smootherstep(17.65f, 18.10f, t);
        float alpha = fadeIn * fadeOut;
        float driftY = (1.0f - fadeIn) * 12.0f;
        compositeOverlay(srgb, w, h, overlays.textAct3, alpha, driftY, 1.0f);
    }

    // --- Act 4: Logo (20.0 s), Product Name UNDER LOGO (21.0 s), Tagline BELOW BOTTLE (21.6 s) ---
    if (t >= 19.95f) {
        if (t >= 20.0f) {
            float logoIn = smootherstep(20.0f, 20.52f, t);
            compositeOverlay(srgb, w, h, overlays.logo, logoIn, (1.0f - logoIn) * 10.0f, 1.0f);
        }
        if (t >= 21.0f) {
            float prodIn = smootherstep(21.0f, 21.50f, t);
            compositeOverlay(srgb, w, h, overlays.textAct4Prod, prodIn, (1.0f - prodIn) * 10.0f, 1.0f);
        }
        if (t >= 21.6f) {
            float tagIn = smootherstep(21.6f, 22.10f, t);
            compositeOverlay(srgb, w, h, overlays.textAct4Tag, tagIn, (1.0f - tagIn) * 10.0f, 1.0f);
        }
    }

    // --- Finale Fade to Pale Blue (24.05 - 24.92 s): #E3F3FA ---
    float fadeToPaleBlue = smootherstep(24.05f, 24.92f, t);
    Vec3 paleBlueSrgb(227.0f / 255.0f, 243.0f / 255.0f, 250.0f / 255.0f);

    outRgb24.resize(size_t(w) * size_t(h) * 3);
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            size_t idx = size_t(y) * w + x;
            Vec3 c = srgb[idx];
            if (fadeToPaleBlue > 0.0f) {
                c = lerp(c, paleBlueSrgb, fadeToPaleBlue);
            }
            float dither = (ign(x, y) - 0.5f) * (1.0f / 255.0f);
            outRgb24[idx * 3 + 0] = uint8_t(clampf((c.x + dither) * 255.0f + 0.5f, 0.0f, 255.0f));
            outRgb24[idx * 3 + 1] = uint8_t(clampf((c.y + dither) * 255.0f + 0.5f, 0.0f, 255.0f));
            outRgb24[idx * 3 + 2] = uint8_t(clampf((c.z + dither) * 255.0f + 0.5f, 0.0f, 255.0f));
        }
    }
}
