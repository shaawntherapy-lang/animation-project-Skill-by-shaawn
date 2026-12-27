#include "bottle.h"
#include "bvh.h"
#include "math_utils.h"
#include "particles.h"
#include "post.h"
#include "scenes.h"
#include "trees.h"

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>

struct EngineAssets {
    LabelTexture labelTex;
    OverlayBank overlays;
    Act1Resources act1Res;
    Act4Resources act4Res;

    bool load(const std::string& assetDir) {
        if (!labelTex.load(assetDir + "/label.bin")) {
            std::fprintf(stderr, "[renderer] ERROR: failed to load %s/label.bin\n", assetDir.c_str());
            return false;
        }
        if (!overlays.loadAll(assetDir)) {
            std::fprintf(stderr, "[renderer] ERROR: failed to load overlay sprites from %s\n", assetDir.c_str());
            return false;
        }
        return true;
    }
};

static void renderSingleActHDR(
    int act,
    float t,
    int w, int h,
    EngineAssets& assets,
    std::vector<Vec3>& hdr
) {
    const size_t numPix = size_t(w) * size_t(h);
    hdr.assign(numPix, Vec3(0.0f));
    std::vector<float> depth(numPix, 130.0f);
    std::vector<uint8_t> tags(numPix, TAG_SKY);

    int vw = std::max(16, w / 4);
    int vh = std::max(16, h / 4);
    std::vector<Vec3> volBuf(size_t(vw) * size_t(vh), Vec3(0.0f));
    std::vector<float> volDepth(size_t(vw) * size_t(vh), 130.0f);

    static constexpr float SS_OX[3] = {0.22f, 0.78f, 0.28f};
    static constexpr float SS_OY[3] = {0.72f, 0.28f, 0.22f};

    auto runAdaptiveSSAA = [&](auto traceFn) {
        std::vector<uint8_t> refine(numPix, 0);
        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                size_t idx = size_t(y) * w + x;
                uint8_t tg = tags[idx];
                if (tg == TAG_BOTTLE_LABEL || tg == TAG_BOTTLE_OTHER) {
                    refine[idx] = 1;
                    continue;
                }
                float lC = luma(hdr[idx]);
                bool edge = false;
                if (x > 0) {
                    size_t n = idx - 1;
                    if (tags[n] != tg || std::fabs(luma(hdr[n]) - lC) > 0.12f) edge = true;
                }
                if (!edge && x + 1 < w) {
                    size_t n = idx + 1;
                    if (tags[n] != tg || std::fabs(luma(hdr[n]) - lC) > 0.12f) edge = true;
                }
                if (!edge && y > 0) {
                    size_t n = idx - size_t(w);
                    if (tags[n] != tg || std::fabs(luma(hdr[n]) - lC) > 0.12f) edge = true;
                }
                if (!edge && y + 1 < h) {
                    size_t n = idx + size_t(w);
                    if (tags[n] != tg || std::fabs(luma(hdr[n]) - lC) > 0.12f) edge = true;
                }
                if (edge) refine[idx] = 1;
            }
        }
        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                size_t idx = size_t(y) * w + x;
                if (!refine[idx]) continue;
                Vec3 acc = hdr[idx];
                for (int s = 0; s < 3; ++s) {
                    acc += traceFn(float(x) + SS_OX[s], float(y) + SS_OY[s], x, y);
                }
                hdr[idx] = acc * 0.25f;
            }
        }
    };

    float bloomThreshold = 1.25f;
    float bloomStrength = 0.16f;

    if (act == 1) {
        assets.act1Res.ensureInit();
        Act1FrameState st;
        st.prepare(assets.act1Res, t, w, h);

        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, w, h);
                PixelSample ps = st.tracePixel(assets.act1Res, r, x, y, true);
                size_t idx = size_t(y) * w + x;
                hdr[idx] = ps.color;
                depth[idx] = ps.depth;
                tags[idx] = ps.tag;
            }
        }
        runAdaptiveSSAA([&](float sx, float sy, int ix, int iy) {
            Ray r = st.cam.makeRay(sx, sy, w, h);
            return st.tracePixel(assets.act1Res, r, ix, iy, false).color;
        });
        for (int y = 0; y < vh; ++y) {
            int fy = std::min(h - 1, (y * h) / vh);
            for (int x = 0; x < vw; ++x) {
                int fx = std::min(w - 1, (x * w) / vw);
                float d = depth[size_t(fy) * w + fx];
                volDepth[size_t(y) * vw + x] = d;
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, vw, vh);
                volBuf[size_t(y) * vw + x] = st.traceVolumetric(assets.act1Res, r, d, ign(x, y));
            }
        }
        gaussianBlurSep(volBuf, vw, vh, 2, 1.0f);
        addVolumetricHalfRes(hdr, depth, w, h, volBuf, volDepth, vw, vh);
        bloomThreshold = 1.18f;
        bloomStrength = 0.20f;
    } else if (act == 2) {
        Act2FrameState st;
        st.prepare(t, w, h);

        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, w, h);
                PixelSample ps = st.tracePixel(r, x, y);
                size_t idx = size_t(y) * w + x;
                hdr[idx] = ps.color;
                depth[idx] = ps.depth;
                tags[idx] = ps.tag;
            }
        }
        runAdaptiveSSAA([&](float sx, float sy, int ix, int iy) {
            Ray r = st.cam.makeRay(sx, sy, w, h);
            return st.tracePixel(r, ix, iy).color;
        });
        for (int y = 0; y < vh; ++y) {
            int fy = std::min(h - 1, (y * h) / vh);
            for (int x = 0; x < vw; ++x) {
                int fx = std::min(w - 1, (x * w) / vw);
                float d = depth[size_t(fy) * w + fx];
                volDepth[size_t(y) * vw + x] = d;
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, vw, vh);
                volBuf[size_t(y) * vw + x] = st.traceVolumetric(r, d, ign(x, y));
            }
        }
        gaussianBlurSep(volBuf, vw, vh, 2, 1.0f);
        addVolumetricHalfRes(hdr, depth, w, h, volBuf, volDepth, vw, vh);
        // Tightly controlled bloom: ONLY active cyan disc emission, ring wave & glow motes bloom!
        bloomThreshold = 1.12f;
        bloomStrength = 0.24f;
    } else if (act == 3) {
        Act3FrameState st;
        st.prepare(t, w, h);

        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, w, h);
                PixelSample ps = st.tracePixel(assets.labelTex, r, x, y);
                size_t idx = size_t(y) * w + x;
                hdr[idx] = ps.color;
                depth[idx] = ps.depth;
                tags[idx] = ps.tag;
            }
        }
        runAdaptiveSSAA([&](float sx, float sy, int ix, int iy) {
            Ray r = st.cam.makeRay(sx, sy, w, h);
            return st.tracePixel(assets.labelTex, r, ix, iy).color;
        });
        for (int y = 0; y < vh; ++y) {
            int fy = std::min(h - 1, (y * h) / vh);
            for (int x = 0; x < vw; ++x) {
                int fx = std::min(w - 1, (x * w) / vw);
                float d = depth[size_t(fy) * w + fx];
                volDepth[size_t(y) * vw + x] = d;
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, vw, vh);
                volBuf[size_t(y) * vw + x] = st.traceVolumetric(r, d, ign(x, y));
            }
        }
        gaussianBlurSep(volBuf, vw, vh, 2, 1.0f);
        addVolumetricHalfRes(hdr, depth, w, h, volBuf, volDepth, vw, vh);
        bloomThreshold = 1.24f;
        bloomStrength = 0.16f;
    } else {
        assets.act4Res.ensureInit();
        Act4FrameState st;
        st.prepare(assets.act4Res, t, w, h);

        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, w, h);
                PixelSample ps = st.tracePixel(assets.labelTex, r, x, y, true);
                size_t idx = size_t(y) * w + x;
                hdr[idx] = ps.color;
                depth[idx] = ps.depth;
                tags[idx] = ps.tag;
            }
        }
        runAdaptiveSSAA([&](float sx, float sy, int ix, int iy) {
            Ray r = st.cam.makeRay(sx, sy, w, h);
            return st.tracePixel(assets.labelTex, r, ix, iy, false).color;
        });
        for (int y = 0; y < vh; ++y) {
            int fy = std::min(h - 1, (y * h) / vh);
            for (int x = 0; x < vw; ++x) {
                int fx = std::min(w - 1, (x * w) / vw);
                float d = depth[size_t(fy) * w + fx];
                volDepth[size_t(y) * vw + x] = d;
                Ray r = st.cam.makeRay(float(x) + 0.5f, float(y) + 0.5f, vw, vh);
                volBuf[size_t(y) * vw + x] = st.traceVolumetric(r, d, ign(x, y));
            }
        }
        gaussianBlurSep(volBuf, vw, vh, 2, 1.0f);
        addVolumetricHalfRes(hdr, depth, w, h, volBuf, volDepth, vw, vh);
        // Ultra-clean high-contrast packshot: ONLY true HDR speculars (> 1.30) softly bloom!
        bloomThreshold = 1.30f;
        bloomStrength = 0.14f;
    }

    applyHDRBloom(hdr, w, h, bloomThreshold, bloomStrength);
}

static void renderFrameAtTime(float t, int w, int h, EngineAssets& assets, std::vector<uint8_t>& outRgb) {
    constexpr float T12 = 5.90f;
    constexpr float T23 = 12.70f;
    constexpr float T34 = 18.30f;
    constexpr float HALF_XFADE = 0.14f;

    std::vector<Vec3> hdr;
    if (t < T12 - HALF_XFADE) {
        renderSingleActHDR(1, t, w, h, assets, hdr);
    } else if (t < T12 + HALF_XFADE) {
        std::vector<Vec3> hA, hB;
        renderSingleActHDR(1, t, w, h, assets, hA);
        renderSingleActHDR(2, t, w, h, assets, hB);
        float blend = smootherstep(T12 - HALF_XFADE, T12 + HALF_XFADE, t);
        hdr.resize(hA.size());
        for (size_t i = 0; i < hdr.size(); ++i) hdr[i] = lerp(hA[i], hB[i], blend);
    } else if (t < T23 - HALF_XFADE) {
        renderSingleActHDR(2, t, w, h, assets, hdr);
    } else if (t < T23 + HALF_XFADE) {
        std::vector<Vec3> hA, hB;
        renderSingleActHDR(2, t, w, h, assets, hA);
        renderSingleActHDR(3, t, w, h, assets, hB);
        float blend = smootherstep(T23 - HALF_XFADE, T23 + HALF_XFADE, t);
        hdr.resize(hA.size());
        for (size_t i = 0; i < hdr.size(); ++i) hdr[i] = lerp(hA[i], hB[i], blend);
    } else if (t < T34 - HALF_XFADE) {
        renderSingleActHDR(3, t, w, h, assets, hdr);
    } else if (t < T34 + HALF_XFADE) {
        std::vector<Vec3> hA, hB;
        renderSingleActHDR(3, t, w, h, assets, hA);
        renderSingleActHDR(4, t, w, h, assets, hB);
        float blend = smootherstep(T34 - HALF_XFADE, T34 + HALF_XFADE, t);
        hdr.resize(hA.size());
        for (size_t i = 0; i < hdr.size(); ++i) hdr[i] = lerp(hA[i], hB[i], blend);
    } else {
        renderSingleActHDR(4, t, w, h, assets, hdr);
    }

    finalizeAndComposite(hdr, w, h, t, assets.overlays, outRgb);
}

int main(int argc, char** argv) {
    bool hasTime = false;
    float singleTime = 0.0f;
    int startFrame = 0;
    int frameCount = 1;
    int width = 1080;
    int height = 1920;
    bool pipeOut = false;
    std::string outPath;
    std::string assetDir = "build/assets";

    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--time" && i + 1 < argc) {
            hasTime = true;
            singleTime = std::strtof(argv[++i], nullptr);
        } else if (arg == "--start" && i + 1 < argc) {
            startFrame = std::atoi(argv[++i]);
        } else if (arg == "--count" && i + 1 < argc) {
            frameCount = std::atoi(argv[++i]);
        } else if (arg == "--width" && i + 1 < argc) {
            width = std::atoi(argv[++i]);
        } else if (arg == "--height" && i + 1 < argc) {
            height = std::atoi(argv[++i]);
        } else if (arg == "--pipe") {
            pipeOut = true;
        } else if (arg == "--out-raw" && i + 1 < argc) {
            outPath = argv[++i];
        } else if (arg == "--assets" && i + 1 < argc) {
            assetDir = argv[++i];
        } else {
            std::fprintf(stderr, "[renderer] Unknown argument: %s\n", arg.c_str());
            return 1;
        }
    }

    if (width < 2 || height < 2) {
        std::fprintf(stderr, "[renderer] Invalid dimensions %dx%d\n", width, height);
        return 1;
    }

    EngineAssets assets;
    if (!assets.load(assetDir)) {
        return 2;
    }

    FILE* outStream = nullptr;
    if (pipeOut) {
        outStream = stdout;
    } else if (!outPath.empty()) {
        outStream = std::fopen(outPath.c_str(), "wb");
        if (!outStream) {
            std::fprintf(stderr, "[renderer] ERROR: cannot open %s for writing\n", outPath.c_str());
            return 3;
        }
    } else {
        outStream = stdout;
    }

    std::vector<uint8_t> rgbBuf;
    if (hasTime) {
        renderFrameAtTime(singleTime, width, height, assets, rgbBuf);
        if (std::fwrite(rgbBuf.data(), 1, rgbBuf.size(), outStream) != rgbBuf.size()) {
            std::fprintf(stderr, "[renderer] ERROR: short write\n");
            return 4;
        }
    } else {
        for (int f = 0; f < frameCount; ++f) {
            int frameIdx = startFrame + f;
            float t = float(frameIdx) / 60.0f;
            renderFrameAtTime(t, width, height, assets, rgbBuf);
            if (std::fwrite(rgbBuf.data(), 1, rgbBuf.size(), outStream) != rgbBuf.size()) {
                std::fprintf(stderr, "[renderer] ERROR: short write on frame %d\n", frameIdx);
                return 4;
            }
        }
    }

    std::fflush(outStream);
    if (!pipeOut && !outPath.empty()) {
        std::fclose(outStream);
    }
    return 0;
}
