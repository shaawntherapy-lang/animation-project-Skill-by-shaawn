#pragma once

#include "math_utils.h"
#include <algorithm>
#include <cstdint>
#include <vector>

enum PrimType : uint8_t {
    PRIM_CAPSULE = 0,
    PRIM_LEAF = 1,
    PRIM_SPHERE = 2
};

struct Prim {
    PrimType type = PRIM_SPHERE;
    uint16_t treeId = 0;
    uint8_t matId = 0;
    uint8_t flags = 0;

    // Capsule: p0, r0, p1, r1, extra0=along0, extra1=along1
    // Leaf:    p0=petiole anchor, p1=half-width uAxis, p2=half-length vAxis, p3=normal,
    //          r0=seed, r1=length, extra0=growthDelay [0..0.45]
    // Sphere:  p0=center, r0=radius, r1=extra(alpha/glow/life)
    Vec3 p0, p1, p2, p3;
    float r0 = 0.0f;
    float r1 = 0.0f;
    float extra0 = 0.0f;
    float extra1 = 0.0f;

    AABB bounds() const {
        AABB b;
        if (type == PRIM_SPHERE) {
            Vec3 r(r0);
            b.mn = p0 - r;
            b.mx = p0 + r;
        } else if (type == PRIM_CAPSULE) {
            Vec3 rA(r0), rB(r1);
            b.expand(p0 - rA);
            b.expand(p0 + rA);
            b.expand(p1 - rB);
            b.expand(p1 + rB);
        } else {
            // Pad leaf AABB 1.12x to fit organic unfolding spring overshoot cleanly
            Vec3 up1 = p1 * 1.12f;
            Vec3 up2 = p2 * 2.24f;
            Vec3 c00 = p0 - up1;
            Vec3 c10 = p0 + up1;
            Vec3 c01 = p0 - up1 + up2;
            Vec3 c11 = p0 + up1 + up2;
            b.expand(c00);
            b.expand(c10);
            b.expand(c01);
            b.expand(c11);
            Vec3 pad(0.002f);
            b.mn = b.mn - pad;
            b.mx = b.mx + pad;
        }
        return b;
    }
};

struct BVHHit {
    float t = INF_F;
    Vec3 pos;
    Vec3 normal;
    float u = 0.0f;
    float v = 0.0f;
    float vein = 0.0f;
    uint32_t primIdx = 0;
    PrimType type = PRIM_SPHERE;
    uint16_t treeId = 0;
    uint8_t matId = 0;
    float extra = 0.0f;
    bool hit = false;
};

// Clean smooth botanical leaf ALPHA MASK (graceful ovate-lanceolate silhouette, zero jagged edges)
// u in [-1, 1] (width), v in [0, 1] (0 = petiole stem attached to twig, 1 = crisp pointed tip)
inline bool evaluateLeafAlphaMask(float u, float v, float seed, float& outVein) {
    if (v < 0.0f || v > 1.0f || std::fabs(u) > 1.02f) return false;

    // Gentle natural botanical asymmetry/curvature along midrib
    float curve = 0.06f * std::sin(v * PI) * (seed - 0.5f);
    float su = std::fabs(u - curve);

    // Smooth pointed ovate-elliptical botanical leaf blade (clean, never torn or jagged!)
    float profile = std::pow(std::sin(std::pow(saturate(v), 0.72f) * PI), 0.90f);
    float maxW = 0.92f * profile;

    // Tiny delicate stem base
    if (v < 0.09f) {
        maxW = std::max(maxW, 0.065f);
    }

    // ALPHA MASK CUTOUT
    if (su > maxW) return false;

    // Subtle procedural midrib & delicate lateral leaf veins
    float midrib = std::exp(-su * su * 180.0f) * smoothstep(1.0f, 0.75f, v);
    float latPhase = std::sin((v * 7.5f - su * 3.0f) * PI);
    float lateral = std::pow(saturate(latPhase), 6.0f) * smoothstep(0.10f, 0.30f, v) * (1.0f - su / std::max(0.05f, maxW));
    outVein = saturate(0.70f * midrib + 0.28f * lateral);
    return true;
}

inline bool intersectSpherePrim(const Ray& ray, const Prim& pr, float tMin, float tMax, BVHHit& out) {
    Vec3 oc = ray.o - pr.p0;
    float b = dot(oc, ray.d);
    float c = dot(oc, oc) - pr.r0 * pr.r0;
    float disc = b * b - c;
    if (disc < 0.0f) return false;
    float sd = std::sqrt(disc);
    float t = -b - sd;
    if (t < tMin || t > tMax) {
        t = -b + sd;
        if (t < tMin || t > tMax) return false;
    }
    out.hit = true;
    out.t = t;
    out.pos = ray.at(t);
    out.normal = normalize(out.pos - pr.p0);
    out.type = PRIM_SPHERE;
    out.matId = pr.matId;
    out.treeId = pr.treeId;
    out.extra = pr.r1;
    out.u = pr.extra0;
    out.v = pr.extra1;
    return true;
}

inline bool intersectCapsulePrim(const Ray& ray, const Prim& pr, float tMin, float tMax, BVHHit& out) {
    Vec3 ba = pr.p1 - pr.p0;
    Vec3 oa = ray.o - pr.p0;
    Vec3 ob = ray.o - pr.p1;
    float rr = pr.r0 - pr.r1;
    float m0 = dot(ba, ba);
    if (m0 < 1e-10f) return false;
    float m1 = dot(ba, oa);
    float m2 = dot(ba, ray.d);
    float m3 = dot(ray.d, oa);
    float m5 = dot(oa, oa);
    float m6 = dot(ob, ray.d);
    float m7 = dot(ob, ob);

    float d2 = m0 - rr * rr;
    float k2 = d2 - m2 * m2;
    float k1 = d2 * m3 - m1 * m2 + m2 * rr * pr.r0;
    float k0 = d2 * m5 - m1 * m1 + m1 * rr * pr.r0 * 2.0f - m0 * pr.r0 * pr.r0;

    float h = k1 * k1 - k0 * k2;
    float bestT = tMax;
    Vec3 bestN(0.0f, 1.0f, 0.0f);
    float bestAlong = 0.0f;
    bool found = false;

    if (h >= 0.0f && std::fabs(k2) > 1e-10f) {
        float sh = std::sqrt(h);
        float t = (k2 > 0.0f) ? ((-k1 - sh) / k2) : ((-k1 + sh) / k2);
        if (t >= tMin && t < bestT) {
            float y = m1 - pr.r0 * rr + t * m2;
            if (y > 0.0f && y < d2) {
                bestT = t;
                bestAlong = saturate((m1 + t * m2) / m0);
                bestN = normalize(d2 * (oa + t * ray.d) - ba * y);
                found = true;
            }
        }
    }

    {
        float h1 = m3 * m3 - m5 + pr.r0 * pr.r0;
        if (h1 >= 0.0f) {
            float t = -m3 - std::sqrt(h1);
            if (t >= tMin && t < bestT) {
                bestT = t;
                bestAlong = 0.0f;
                bestN = normalize(oa + ray.d * t);
                found = true;
            }
        }
    }
    {
        float h2 = m6 * m6 - m7 + pr.r1 * pr.r1;
        if (h2 >= 0.0f) {
            float t = -m6 - std::sqrt(h2);
            if (t >= tMin && t < bestT) {
                bestT = t;
                bestAlong = 1.0f;
                bestN = normalize(ob + ray.d * t);
                found = true;
            }
        }
    }

    if (!found) return false;
    out.hit = true;
    out.t = bestT;
    out.pos = ray.at(bestT);
    out.normal = bestN;
    out.type = PRIM_CAPSULE;
    out.treeId = pr.treeId;
    out.matId = pr.matId;
    Vec3 rel = out.pos - (pr.p0 + ba * bestAlong);
    out.u = std::atan2(rel.z, rel.x) * (0.5f * INV_PI) + 0.5f;
    out.v = lerpf(pr.extra0, pr.extra1, bestAlong);
    out.extra = bestAlong;
    return true;
}

inline bool intersectLeafPrim(const Ray& ray, const Prim& pr, float tMin, float tMax,
                              const float* leafGrowth, BVHHit& out) {
    float gTree = leafGrowth ? leafGrowth[pr.treeId] : 1.0f;
    // Per-leaf staggered unfolding with a delicate organic spring overshoot!
    float p = saturate((gTree - pr.extra0) / 0.58f);
    if (p <= 0.015f) return false;
    float g = (p >= 1.0f)
        ? 1.0f
        : (smootherstep(0.0f, 1.0f, p) + 0.14f * std::sin(p * PI) * smoothstep(0.42f, 0.86f, p));
    if (g <= 0.02f) return false;

    float denom = dot(ray.d, pr.p3);
    if (std::fabs(denom) < 1e-6f) return false;
    float t = dot(pr.p0 - ray.o, pr.p3) / denom;
    if (t < tMin || t > tMax) return false;

    Vec3 hitP = ray.at(t);
    Vec3 rel = hitP - pr.p0;

    float invG = 1.0f / g;
    float uLen2 = length2(pr.p1);
    float vLen2 = length2(pr.p2);
    if (uLen2 < 1e-10f || vLen2 < 1e-10f) return false;

    float u = (dot(rel, pr.p1) / uLen2) * invG;
    float v = (dot(rel, pr.p2) / (2.0f * vLen2)) * invG;

    float vein = 0.0f;
    if (!evaluateLeafAlphaMask(u, v, pr.r0, vein)) return false;

    out.hit = true;
    out.t = t;
    out.pos = hitP;
    Vec3 N = denom < 0.0f ? pr.p3 : -pr.p3;
    N = normalize(N + normalize(pr.p1) * (u * 0.22f));
    out.normal = N;
    out.u = u;
    out.v = v;
    out.vein = vein;
    out.type = PRIM_LEAF;
    out.treeId = pr.treeId;
    out.matId = pr.matId;
    out.extra = pr.r0;
    return true;
}

struct BVHNode {
    AABB box;
    uint32_t leftFirst = 0;
    uint32_t count = 0;
};

class SceneBVH {
public:
    std::vector<Prim> prims;
    std::vector<BVHNode> nodes;

    void clear() {
        prims.clear();
        nodes.clear();
    }

    void build() {
        nodes.clear();
        if (prims.empty()) return;

        std::vector<AABB> boxes(prims.size());
        std::vector<Vec3> centroids(prims.size());
        for (size_t i = 0; i < prims.size(); ++i) {
            boxes[i] = prims[i].bounds();
            centroids[i] = boxes[i].center();
        }

        nodes.reserve(prims.size() * 2);
        nodes.emplace_back();
        buildNode(0, 0, uint32_t(prims.size()), boxes, centroids);
    }

    bool intersect(const Ray& ray, float tMin, float tMax, BVHHit& best, const float* leafGrowth = nullptr) const {
        if (nodes.empty()) return false;
        Vec3 invD(
            std::fabs(ray.d.x) > 1e-9f ? 1.0f / ray.d.x : (ray.d.x >= 0 ? 1e9f : -1e9f),
            std::fabs(ray.d.y) > 1e-9f ? 1.0f / ray.d.y : (ray.d.y >= 0 ? 1e9f : -1e9f),
            std::fabs(ray.d.z) > 1e-9f ? 1.0f / ray.d.z : (ray.d.z >= 0 ? 1e9f : -1e9f)
        );

        float rootT = 0.0f;
        if (!nodes[0].box.intersect(ray.o, invD, tMin, tMax, rootT)) return false;

        uint32_t stack[64];
        int sp = 0;
        stack[sp++] = 0;
        best.t = tMax;
        best.hit = false;

        while (sp > 0) {
            const BVHNode& node = nodes[stack[--sp]];
            if (node.count > 0) {
                for (uint32_t i = 0; i < node.count; ++i) {
                    uint32_t idx = node.leftFirst + i;
                    const Prim& pr = prims[idx];
                    BVHHit h;
                    bool ok = false;
                    if (pr.type == PRIM_CAPSULE) ok = intersectCapsulePrim(ray, pr, tMin, best.t, h);
                    else if (pr.type == PRIM_LEAF) ok = intersectLeafPrim(ray, pr, tMin, best.t, leafGrowth, h);
                    else ok = intersectSpherePrim(ray, pr, tMin, best.t, h);
                    if (ok && h.t < best.t) {
                        h.primIdx = idx;
                        best = h;
                    }
                }
            } else {
                uint32_t c0 = node.leftFirst;
                uint32_t c1 = node.leftFirst + 1;
                float t0 = INF_F, t1 = INF_F;
                bool h0 = nodes[c0].box.intersect(ray.o, invD, tMin, best.t, t0);
                bool h1 = nodes[c1].box.intersect(ray.o, invD, tMin, best.t, t1);
                if (h0 && h1) {
                    if (sp < 62) {
                        if (t0 < t1) {
                            stack[sp++] = c1;
                            stack[sp++] = c0;
                        } else {
                            stack[sp++] = c0;
                            stack[sp++] = c1;
                        }
                    }
                } else if (h0 && sp < 63) {
                    stack[sp++] = c0;
                } else if (h1 && sp < 63) {
                    stack[sp++] = c1;
                }
            }
        }
        return best.hit;
    }

    bool occluded(const Ray& ray, float tMin, float tMax, const float* leafGrowth = nullptr) const {
        if (nodes.empty()) return false;
        Vec3 invD(
            std::fabs(ray.d.x) > 1e-9f ? 1.0f / ray.d.x : (ray.d.x >= 0 ? 1e9f : -1e9f),
            std::fabs(ray.d.y) > 1e-9f ? 1.0f / ray.d.y : (ray.d.y >= 0 ? 1e9f : -1e9f),
            std::fabs(ray.d.z) > 1e-9f ? 1.0f / ray.d.z : (ray.d.z >= 0 ? 1e9f : -1e9f)
        );
        float rootT = 0.0f;
        if (!nodes[0].box.intersect(ray.o, invD, tMin, tMax, rootT)) return false;

        uint32_t stack[64];
        int sp = 0;
        stack[sp++] = 0;
        BVHHit dummy;
        while (sp > 0) {
            const BVHNode& node = nodes[stack[--sp]];
            if (node.count > 0) {
                for (uint32_t i = 0; i < node.count; ++i) {
                    const Prim& pr = prims[node.leftFirst + i];
                    bool ok = false;
                    if (pr.type == PRIM_CAPSULE) ok = intersectCapsulePrim(ray, pr, tMin, tMax, dummy);
                    else if (pr.type == PRIM_LEAF) ok = intersectLeafPrim(ray, pr, tMin, tMax, leafGrowth, dummy);
                    else ok = intersectSpherePrim(ray, pr, tMin, tMax, dummy);
                    if (ok) return true;
                }
            } else {
                uint32_t c0 = node.leftFirst;
                uint32_t c1 = node.leftFirst + 1;
                float t0 = INF_F, t1 = INF_F;
                if (nodes[c0].box.intersect(ray.o, invD, tMin, tMax, t0) && sp < 63) stack[sp++] = c0;
                if (nodes[c1].box.intersect(ray.o, invD, tMin, tMax, t1) && sp < 63) stack[sp++] = c1;
            }
        }
        return false;
    }

private:
    void buildNode(uint32_t nodeIdx, uint32_t first, uint32_t count,
                   std::vector<AABB>& boxes, std::vector<Vec3>& centroids) {
        AABB bounds;
        AABB cBounds;
        for (uint32_t i = first; i < first + count; ++i) {
            bounds.expand(boxes[i]);
            cBounds.expand(centroids[i]);
        }
        nodes[nodeIdx].box = bounds;

        if (count <= 4) {
            nodes[nodeIdx].leftFirst = first;
            nodes[nodeIdx].count = count;
            return;
        }

        Vec3 ext = cBounds.extent();
        int axis = 0;
        if (ext.y > ext.x) axis = 1;
        if (ext.z > ext[axis]) axis = 2;

        if (ext[axis] < 1e-6f) {
            nodes[nodeIdx].leftFirst = first;
            nodes[nodeIdx].count = count;
            return;
        }

        float splitPos = 0.5f * (cBounds.mn[axis] + cBounds.mx[axis]);
        uint32_t i = first;
        uint32_t j = first + count - 1;
        while (i <= j) {
            if (centroids[i][axis] < splitPos) {
                ++i;
            } else {
                std::swap(prims[i], prims[j]);
                std::swap(boxes[i], boxes[j]);
                std::swap(centroids[i], centroids[j]);
                if (j == 0) break;
                --j;
            }
        }

        uint32_t leftCount = i - first;
        if (leftCount == 0 || leftCount == count) {
            leftCount = count / 2;
        }

        uint32_t leftIdx = uint32_t(nodes.size());
        nodes.emplace_back();
        nodes.emplace_back();
        nodes[nodeIdx].leftFirst = leftIdx;
        nodes[nodeIdx].count = 0;

        buildNode(leftIdx, first, leftCount, boxes, centroids);
        buildNode(leftIdx + 1, first + leftCount, count - leftCount, boxes, centroids);
    }
};
