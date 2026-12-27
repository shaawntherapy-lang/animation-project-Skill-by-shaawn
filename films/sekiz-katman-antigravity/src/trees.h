#pragma once

#include "bvh.h"
#include "math_utils.h"
#include <cmath>
#include <vector>

struct TreeInfo {
    Vec3 rootPos;
    float distFromImpact = 0.0f;
    float scale = 1.0f;
    uint16_t treeId = 0;
};

// Exact Act 1 camera-projected guard for the title zone (canvas x=270..830, y=270..410, t=0.1..1.8 s).
// Used ONLY at main-limb origin (depth 0 -> 1) so every surviving limb and sub-crown grows 100% naturally
// and round without any wall-clipping or mid-branch deflection.
struct Act1TitleGuard {
    struct CamSnap {
        Vec3 eye, fwd, right, up;
        float invScaleX, invScaleY, pxPerUnit;
    };
    CamSnap snaps[3];

    Act1TitleGuard() {
        const float times[3] = {0.08f, 0.95f, 1.85f};
        const float tanHalfY = std::tan(52.0f * (PI / 360.0f));
        const float aspect = 1080.0f / 1920.0f;
        for (int i = 0; i < 3; ++i) {
            float uDolly = smootherstep(0.0f, 3.2f, times[i]);
            Vec3 eye = lerp(Vec3(0.0f, 1.24f, 6.55f), Vec3(0.0f, 1.12f, 5.85f), uDolly);
            Vec3 target = lerp(Vec3(0.0f, 0.30f, 0.0f), Vec3(0.0f, 0.28f, 0.0f), uDolly);
            Vec3 fwd = normalize(target - eye);
            Vec3 right = normalize(cross(fwd, Vec3(0.0f, 1.0f, 0.0f)));
            Vec3 up = cross(right, fwd);
            snaps[i] = {eye, fwd, right, up, 1.0f / (aspect * tanHalfY), 1.0f / tanHalfY, 960.0f / tanHalfY};
        }
    }

    inline bool pointHitsTitle(const Vec3& p, float r, float padPx = 6.0f) const {
        for (int i = 0; i < 3; ++i) {
            const CamSnap& c = snaps[i];
            Vec3 rel = p - c.eye;
            float zCam = dot(rel, c.fwd);
            if (zCam <= 0.1f) continue;
            float u = dot(rel, c.right) / zCam;
            float v = dot(rel, c.up) / zCam;
            float px = 540.0f * (1.0f + u * c.invScaleX);
            float py = 960.0f * (1.0f - v * c.invScaleY);
            float rPx = (r / zCam) * c.pxPerUnit + padPx;
            if (px + rPx >= 270.0f && px - rPx <= 830.0f &&
                py + rPx >= 270.0f && py - rPx <= 410.0f) {
                return true;
            }
        }
        return false;
    }

    // Check every wood capsule in a candidate main-limb subtree against the title zone
    inline bool limbHitsTitle(const std::vector<Prim>& cand) const {
        for (const auto& pr : cand) {
            if (pr.type != PRIM_CAPSULE) continue;
            for (int k = 0; k <= 4; ++k) {
                float f = float(k) * 0.25f;
                Vec3 pt = lerp(pr.p0, pr.p1, f);
                float r = lerpf(pr.r0, pr.r1, f);
                if (pointHitsTitle(pt, r, 6.0f)) return true;
            }
        }
        return false;
    }

    // Prevent any single long limb from jutting awkwardly into the center sky corridor (x=365..715)
    inline bool limbOverreachesCenter(const std::vector<Prim>& cand, float rootX) const {
        const CamSnap& c = snaps[1];
        for (const auto& pr : cand) {
            if (pr.type != PRIM_CAPSULE) continue;
            for (int k = 0; k <= 2; ++k) {
                Vec3 pt = lerp(pr.p0, pr.p1, float(k) * 0.5f);
                Vec3 rel = pt - c.eye;
                float zCam = dot(rel, c.fwd);
                if (zCam <= 0.1f) continue;
                float px = 540.0f * (1.0f + (dot(rel, c.right) / zCam) * c.invScaleX);
                if (rootX < 0.0f && px > 365.0f) return true;
                if (rootX > 0.0f && px < 715.0f) return true;
            }
        }
        return false;
    }
};

struct FractalForest {
    SceneBVH bvh;
    std::vector<TreeInfo> trees;

    // Recursive organic 3D fractal tree builder with smoothly curved branches & lush small alpha-masked leaves
    void generateBranch(
        uint16_t treeId,
        const Vec3& start,
        const Vec3& dir,
        float length,
        float radius,
        int depth,
        int maxDepth,
        float alongBase,
        uint32_t& rng,
        bool denseCanopy,
        float leafSizeWorld,
        float spreadMult,
        std::vector<Prim>& outPrims,
        bool avoidTitleZone = false,
        float crownScale = 1.0f,
        float treeRootX = 0.0f,
        bool lushLeaves = false
    ) {
        auto nextRand = [&]() -> float {
            rng = hashU32(rng + 0x9e3779b9u);
            return float(rng & 0x00FFFFFFu) * (1.0f / 16777216.0f);
        };

        // Smooth curved multi-segment trunk & boughs (natural round silhouettes, zero wall-clipping!)
        int segs = (depth == 0) ? 4 : ((depth == 1) ? 3 : ((depth == 2) ? 2 : 1));
        Vec3 curP = start;
        Vec3 curD = normalize(dir);
        float curR = radius;
        float curAlong = alongBase;
        float segLen = length / float(segs);

        // Gentle organic curve bias per branch so limbs arc naturally instead of zigzagging
        Vec3 curveBias(
            (nextRand() - 0.5f) * 0.24f,
            0.05f + (nextRand() - 0.42f) * 0.14f,
            (nextRand() - 0.5f) * 0.24f
        );

        Vec3 shoulderP = start;
        float shoulderR = radius;
        float shoulderAlong = alongBase;

        for (int s = 0; s < segs; ++s) {
            float taper = (depth == 0 && s == 0) ? 0.78f
                        : (depth == maxDepth ? 0.45f : (segs >= 3 ? 0.88f : 0.76f));
            float nextR = std::max(0.0042f, curR * taper);

            Vec3 jitter(
                (nextRand() - 0.5f) * 0.14f,
                (nextRand() - 0.42f) * 0.10f,
                (nextRand() - 0.5f) * 0.14f
            );
            Vec3 segDir = normalize(curD + (curveBias + jitter) * (0.20f + 0.14f * float(depth)));
            Vec3 nextP = curP + segDir * segLen;

            Prim cap;
            cap.type = PRIM_CAPSULE;
            cap.treeId = treeId;
            cap.matId = 0;
            cap.p0 = curP;
            cap.p1 = nextP;
            cap.r0 = curR;
            cap.r1 = nextR;
            cap.extra0 = curAlong;
            cap.extra1 = curAlong + segLen;
            outPrims.push_back(cap);

            // Spawn lush dense clusters of small crisp alpha-masked botanical leaves on outer limbs & twigs
            if (depth >= maxDepth - 2) {
                int leafCount;
                if (lushLeaves) {
                    leafCount = (depth == maxDepth)
                        ? (denseCanopy ? 31 : 26)
                        : (depth == maxDepth - 1 ? (denseCanopy ? 18 : 14) : (denseCanopy ? 10 : 7));
                } else {
                    leafCount = (depth == maxDepth)
                        ? (denseCanopy ? 28 : 24)
                        : (depth == maxDepth - 1 ? (denseCanopy ? 16 : 13) : (denseCanopy ? 8 : 6));
                }

                Vec3 T, B;
                makeONB(segDir, T, B);
                float growthDelay = clampf(0.03f + 0.12f * float(depth - (maxDepth - 2)) + nextRand() * 0.10f, 0.0f, 0.40f);

                for (int l = 0; l < leafCount; ++l) {
                    float frac = 0.08f + 0.92f * (float(l) + nextRand() * 0.75f) / float(leafCount);
                    Vec3 basePt = lerp(curP, nextP, saturate(frac));
                    float az = float(l) * 2.399963f + nextRand() * 0.85f;
                    float elev = 0.14f + nextRand() * 0.82f;
                    Vec3 radial = T * std::cos(az) + B * std::sin(az);

                    // Airy leafy sprig volume around twigs
                    float clusterOffset = (depth == maxDepth)
                        ? (leafSizeWorld * (0.35f + 2.15f * nextRand()))
                        : (leafSizeWorld * (0.20f + 1.25f * nextRand()));
                    Vec3 anchor = basePt + radial * clusterOffset + Vec3(0.0f, (nextRand() - 0.35f) * clusterOffset * 0.75f, 0.0f);

                    Vec3 leafDir = normalize(radial * (1.0f - elev * 0.32f) + segDir * 0.32f + Vec3(0.0f, 0.22f + (nextRand() - 0.45f) * 0.45f, 0.0f));
                    Vec3 refUp = (std::fabs(leafDir.y) < 0.92f) ? Vec3(0.0f, 1.0f, 0.0f) : Vec3(1.0f, 0.0f, 0.0f);
                    Vec3 side = normalize(cross(leafDir, refUp + radial * 0.35f));
                    Vec3 leafN = normalize(cross(side, leafDir));

                    float lLen = leafSizeWorld * lerpf(0.76f, 1.38f, nextRand());
                    float lWid = lLen * lerpf(0.42f, 0.58f, nextRand());

                    Prim leaf;
                    leaf.type = PRIM_LEAF;
                    leaf.treeId = treeId;
                    leaf.matId = 1;
                    leaf.p0 = anchor;
                    leaf.p1 = side * lWid;
                    leaf.p2 = leafDir * (lLen * 0.5f);
                    leaf.p3 = leafN;
                    leaf.r0 = nextRand();
                    leaf.r1 = lLen;
                    leaf.extra0 = growthDelay;
                    outPrims.push_back(leaf);
                }
            }

            if (depth == 0 && s == segs - 2) {
                shoulderP = nextP;
                shoulderR = nextR;
                shoulderAlong = curAlong + segLen;
            }

            curP = nextP;
            curD = segDir;
            curR = nextR;
            curAlong += segLen;
        }

        if (depth >= maxDepth) return;

        // Act 1 trunk fork (depth 0 -> 1): grow every main limb 100% freely and naturally round;
        // ONLY turn or omit a main limb at its origin if its natural subtree would enter the title zone!
        if (avoidTitleZone && depth == 0) {
            Act1TitleGuard guard;
            constexpr int numPrimary = 3;
            Vec3 T, B;
            makeONB(curD, T, B);
            float baseAz = nextRand() * TWO_PI;
            float radScale = lerpf(1.0f, crownScale, 0.55f);

            Vec3 initDir[numPrimary];
            float initLen[numPrimary];
            float initRad[numPrimary];
            uint32_t initRng[numPrimary];
            bool accepted[numPrimary] = {false, false, false};

            for (int c = 0; c < numPrimary; ++c) {
                float az = baseAz + float(c) * (TWO_PI / float(numPrimary)) + (nextRand() - 0.5f) * 0.55f;
                float spread = 0.52f * spreadMult + (nextRand() - 0.38f) * 0.28f;
                Vec3 radial = T * std::cos(az) + B * std::sin(az);
                initDir[c] = normalize(curD * std::cos(spread) + radial * std::sin(spread) + Vec3(0.0f, 0.14f, 0.0f));
                float lenFactor = (0.64f + 0.18f * nextRand()) * crownScale;
                initLen[c] = length * lenFactor;
                initRad[c] = std::max(0.0045f, curR * 0.62f * radScale);
                initRng[c] = hashU32(rng ^ (0x51f23a7bu + uint32_t(c) * 0x9e3779b9u));
                nextRand();
            }

            std::vector<Prim> cand;
            cand.reserve(900);
            std::vector<Vec3> acceptedDirs;
            acceptedDirs.reserve(4);

            auto tryLimb = [&](const Vec3& origP, float origAlong, const Vec3& d, float l, float r, uint32_t seed) -> bool {
                cand.clear();
                uint32_t rState = seed;
                generateBranch(
                    treeId, origP, d, l, r, 1, maxDepth, origAlong, rState,
                    denseCanopy, leafSizeWorld, spreadMult, cand,
                    false, 1.0f, treeRootX, lushLeaves
                );
                return !guard.limbHitsTitle(cand) && !guard.limbOverreachesCenter(cand, treeRootX);
            };

            auto isSeparated = [&](const Vec3& d) -> bool {
                for (const auto& prev : acceptedDirs) {
                    if (dot(d, prev) > 0.86f) return false;
                }
                return true;
            };

            // Pass 1: accept all naturally clear main limbs completely untouched
            for (int c = 0; c < numPrimary; ++c) {
                if (tryLimb(curP, curAlong, initDir[c], initLen[c], initRad[c], initRng[c])) {
                    outPrims.insert(outPrims.end(), cand.begin(), cand.end());
                    accepted[c] = true;
                    acceptedDirs.push_back(initDir[c]);
                }
            }

            // Pass 2: turn only colliding main limbs at their origin (or omit cleanly if none fits)
            const float inwardSign = (treeRootX < 0.0f) ? 1.0f : -1.0f;
            bool usedLowerInward = false;
            for (int c = 0; c < numPrimary; ++c) {
                if (accepted[c]) continue;
                bool placed = false;
                bool isInward = (initDir[c].x * inwardSign > 0.10f);

                // For an inward-facing limb, first try lowering its origin pitch so it arcs naturally below y=430
                if (isInward && !usedLowerInward) {
                    Vec3 horiz(initDir[c].x, 0.0f, initDir[c].z);
                    Vec3 baseH = (dot(horiz, horiz) > 1e-8f) ? normalize(horiz) : Vec3(inwardSign, 0.0f, 0.0f);
                    struct LowerTry { float pitchY, yawDelta, lenM; };
                    const LowerTry lowers[] = {
                        {0.52f,  0.00f, 0.90f},
                        {0.42f,  0.00f, 0.86f},
                        {0.42f,  0.28f, 0.86f},
                        {0.42f, -0.28f, 0.86f},
                        {0.34f,  0.00f, 0.82f},
                    };
                    for (int k = 0; k < 5; ++k) {
                        Vec3 rotH = Mat3::rotY(lowers[k].yawDelta).mul(baseH);
                        float hScale = std::sqrt(std::max(0.0f, 1.0f - lowers[k].pitchY * lowers[k].pitchY));
                        Vec3 tryDir = normalize(rotH * hScale + Vec3(0.0f, lowers[k].pitchY, 0.0f));
                        if (!isSeparated(tryDir)) continue;
                        uint32_t trySeed = hashU32(initRng[c] + uint32_t(k + 1) * 0x27d4eb2du);
                        if (tryLimb(curP, curAlong, tryDir, initLen[c] * lowers[k].lenM, initRad[c], trySeed)) {
                            outPrims.insert(outPrims.end(), cand.begin(), cand.end());
                            acceptedDirs.push_back(tryDir);
                            usedLowerInward = true;
                            placed = true;
                            break;
                        }
                    }
                }

                // Otherwise rotate its origin azimuth smoothly around Y toward fore/aft/outer 3D space
                if (!placed) {
                    struct YawTry { float deltaYaw, lenM; };
                    const YawTry yaws[] = {
                        { 0.42f, 0.98f}, {-0.42f, 0.98f},
                        { 0.78f, 0.96f}, {-0.78f, 0.96f},
                        { 1.15f, 0.95f}, {-1.15f, 0.95f},
                        { 1.55f, 0.92f}, {-1.55f, 0.92f},
                        { 0.60f, 0.85f}, {-0.60f, 0.85f},
                        { 1.05f, 0.85f}, {-1.05f, 0.85f},
                    };
                    for (int k = 0; k < 12; ++k) {
                        Vec3 tryDir = normalize(Mat3::rotY(yaws[k].deltaYaw).mul(initDir[c]));
                        if (!isSeparated(tryDir)) continue;
                        uint32_t trySeed = hashU32(initRng[c] + uint32_t(k + 11) * 0x165667b1u);
                        if (tryLimb(curP, curAlong, tryDir, initLen[c] * yaws[k].lenM, initRad[c], trySeed)) {
                            outPrims.insert(outPrims.end(), cand.begin(), cand.end());
                            acceptedDirs.push_back(tryDir);
                            placed = true;
                            break;
                        }
                    }
                }
                // If still !placed, limb is cleanly omitted at its origin.
            }

            // If no surviving primary limb reaches inward, add one natural staggered lower-shoulder bough
            // (~88% up trunk, above horizon) so lush foliage below y=430 frames inward toward x~330 / x~750!
            bool hasInwardLimb = usedLowerInward;
            for (const auto& d : acceptedDirs) {
                if (d.x * inwardSign > 0.28f) hasInwardLimb = true;
            }
            if (!hasInwardLimb && maxDepth >= 4) {
                Vec3 stagP = lerp(shoulderP, curP, 0.52f);
                float stagR = lerpf(shoulderR, curR, 0.52f);
                float stagAlong = lerpf(shoulderAlong, curAlong, 0.52f);
                float zBias = (nextRand() - 0.5f) * 0.42f;
                Vec3 baseInH = normalize(Vec3(inwardSign, 0.0f, zBias));
                float shoulderLen = length * 0.62f * crownScale;
                float shoulderRad = std::max(0.0045f, stagR * 0.55f * radScale);
                uint32_t shSeed = hashU32(rng ^ 0x71b3c92du);

                struct ShoulderTry { float pitchY, yawDelta, lenM; };
                const ShoulderTry shTries[] = {
                    {0.50f,  0.00f, 1.00f},
                    {0.42f,  0.00f, 0.94f},
                    {0.42f,  0.26f, 0.92f},
                    {0.42f, -0.26f, 0.92f},
                    {0.34f,  0.00f, 0.86f},
                };
                for (int k = 0; k < 5; ++k) {
                    Vec3 rotH = Mat3::rotY(shTries[k].yawDelta).mul(baseInH);
                    float hScale = std::sqrt(std::max(0.0f, 1.0f - shTries[k].pitchY * shTries[k].pitchY));
                    Vec3 tryDir = normalize(rotH * hScale + Vec3(0.0f, shTries[k].pitchY, 0.0f));
                    if (!isSeparated(tryDir)) continue;
                    uint32_t trySeed = hashU32(shSeed + uint32_t(k + 1) * 0x3c6ef372u);
                    if (tryLimb(stagP, stagAlong, tryDir, shoulderLen * shTries[k].lenM, shoulderRad, trySeed)) {
                        outPrims.insert(outPrims.end(), cand.begin(), cand.end());
                        break;
                    }
                }
            }
            return;
        }

        int numChildren = (depth == 0)
            ? (nextRand() < 0.65f ? 3 : 2)
            : ((depth <= 2) ? (nextRand() < 0.52f ? 3 : 2) : 2);

        Vec3 T, B;
        makeONB(curD, T, B);
        float baseAz = nextRand() * TWO_PI;

        for (int c = 0; c < numChildren; ++c) {
            float az = baseAz + float(c) * (TWO_PI / float(numChildren)) + (nextRand() - 0.5f) * 0.95f;
            float spread = (depth == 0 ? 0.52f : 0.64f) * spreadMult + (nextRand() - 0.38f) * 0.32f;
            Vec3 radial = T * std::cos(az) + B * std::sin(az);
            Vec3 childDir = normalize(curD * std::cos(spread) + radial * std::sin(spread) + Vec3(0.0f, 0.14f, 0.0f));
            float lenFactor = 0.64f + 0.18f * nextRand();
            float radFactor = (numChildren == 3) ? 0.62f : 0.69f;
            generateBranch(
                treeId,
                curP,
                childDir,
                length * lenFactor,
                std::max(0.0045f, curR * radFactor),
                depth + 1,
                maxDepth,
                curAlong,
                rng,
                denseCanopy,
                leafSizeWorld,
                spreadMult,
                outPrims,
                false,
                1.0f,
                treeRootX,
                lushLeaves
            );
        }
    }

    void addTree(const Vec3& root, float scale, float leanX, float leanZ,
                 int maxDepth, uint32_t seed, const Vec2& impactXZ,
                 bool denseCanopy, float leafSizeWorld, float spreadMult = 1.0f,
                 float trunkHeightMult = 1.0f, float trunkRadMult = 1.0f,
                 bool avoidTitleZone = false, float crownScale = 1.0f) {
        uint16_t tid = uint16_t(trees.size());
        TreeInfo info;
        info.rootPos = root;
        info.scale = scale;
        info.treeId = tid;
        info.distFromImpact = length(Vec2(root.x - impactXZ.x, root.z - impactXZ.y));
        trees.push_back(info);

        uint32_t rng = hashU32(seed);
        auto nextRand = [&]() -> float {
            rng = hashU32(rng + 0x9e3779b9u);
            return float(rng & 0x00FFFFFFu) * (1.0f / 16777216.0f);
        };

        float baseTrunkR = 0.105f * scale * trunkRadMult * lerpf(0.88f, 1.15f, nextRand());

        // Deeply buried root anchor + 4 flared surface buttress roots gripping firmly into the ground!
        Vec3 buriedBase = root - Vec3(0.0f, 0.70f, 0.0f);
        {
            Prim anchor;
            anchor.type = PRIM_CAPSULE;
            anchor.treeId = tid;
            anchor.matId = 0;
            anchor.p0 = buriedBase;
            anchor.p1 = root + Vec3(0.0f, 0.24f * scale, 0.0f);
            anchor.r0 = baseTrunkR * 1.58f;
            anchor.r1 = baseTrunkR * 1.16f;
            anchor.extra0 = -0.70f;
            anchor.extra1 = 0.24f * scale;
            bvh.prims.push_back(anchor);

            for (int r = 0; r < 4; ++r) {
                float ang = float(r) * (TWO_PI * 0.25f) + (nextRand() - 0.5f) * 0.70f;
                float rDist = (0.32f + 0.22f * nextRand()) * scale;
                Vec3 rootStart = root + Vec3(std::cos(ang) * baseTrunkR * 0.42f, 0.14f * scale, std::sin(ang) * baseTrunkR * 0.42f);
                Vec3 rootEnd = root + Vec3(std::cos(ang) * rDist, -0.42f, std::sin(ang) * rDist);
                Prim rp;
                rp.type = PRIM_CAPSULE;
                rp.treeId = tid;
                rp.matId = 0;
                rp.p0 = rootStart;
                rp.p1 = rootEnd;
                rp.r0 = baseTrunkR * 0.58f;
                rp.r1 = baseTrunkR * 0.22f;
                rp.extra0 = 0.0f;
                rp.extra1 = rDist;
                bvh.prims.push_back(rp);
            }
        }

        Vec3 trunkDir = normalize(Vec3(leanX, 1.0f, leanZ));
        generateBranch(
            tid,
            root + Vec3(0.0f, 0.15f * scale, 0.0f),
            trunkDir,
            1.15f * scale * trunkHeightMult * lerpf(0.90f, 1.12f, nextRand()),
            baseTrunkR * 1.12f,
            0,
            maxDepth,
            0.15f * scale,
            rng,
            denseCanopy,
            leafSizeWorld,
            spreadMult,
            bvh.prims,
            avoidTitleZone,
            crownScale,
            root.x,
            avoidTitleZone // slightly denser lush foliage for Act 1 rebirth canopies; Act 4 untouched
        );
    }

    void finalize() {
        bvh.build();
    }
};

// Build Act 1 rebirth forest: sculptural organic trees with natural unclipped round crowns!
// Trees sit further outward (outer half of front crowns naturally exiting frame edges), crowns scaled ~18%
// down, and ONLY main limbs that would enter the title zone (x=270..830, y=270..410) are turned or omitted
// at their origin — while lush lower foliage reaches organically inward to x~330 and x~750 below y=430.
template <typename HeightFn>
inline void buildAct1Forest(FractalForest& forest, HeightFn getTerrainMinY) {
    forest.bvh.clear();
    forest.trees.clear();
    Vec2 impactXZ(0.0f, 1.15f);

    struct TreeSpec {
        float x, z, scale, leanX, leanZ, spread, trunkH, crownScale;
        int depth;
        uint32_t seed;
    };
    const TreeSpec specs[] = {
        // Left mossy bank (trunks & roots visible inside left edge, outer half of front crown leaves frame)
        {-1.60f, -0.55f, 0.88f, -0.05f, -0.04f, 1.04f, 0.92f, 0.82f, 4, 1117u},
        {-2.14f, -3.65f, 1.14f, -0.02f,  0.04f, 1.08f, 0.96f, 0.82f, 4, 2113u},
        {-2.42f, -7.50f, 1.22f,  0.03f,  0.02f, 1.16f, 0.78f, 0.83f, 4, 3137u},
        {-4.25f, -11.4f, 1.56f,  0.02f, -0.02f, 1.08f, 0.92f, 0.84f, 3, 4157u},
        // Right mossy bank (natural asymmetry, outer half of front crown leaves frame)
        { 1.58f, -0.45f, 0.86f,  0.05f, -0.04f, 1.02f, 0.90f, 0.82f, 4, 5179u},
        { 2.10f, -3.35f, 1.12f,  0.02f,  0.05f, 1.06f, 0.96f, 0.82f, 4, 6199u},
        { 2.38f, -7.15f, 1.18f, -0.03f,  0.03f, 1.16f, 0.77f, 0.83f, 4, 7219u},
        { 4.18f, -11.0f, 1.52f, -0.02f, -0.02f, 1.08f, 0.90f, 0.84f, 3, 8243u},
    };

    for (const auto& sp : specs) {
        float y = getTerrainMinY(sp.x, sp.z);
        forest.addTree(
            Vec3(sp.x, y, sp.z),
            sp.scale,
            sp.leanX,
            sp.leanZ,
            sp.depth,
            sp.seed,
            impactXZ,
            true,
            0.068f * sp.scale, // dense small fresh botanical leaves
            sp.spread,
            sp.trunkH,
            0.88f,
            true,          // keep title zone x=270..830, y=270..410 clear at main-limb origin only
            sp.crownScale  // ~18% smaller natural round crowns
        );
    }
    forest.finalize();
}

// Build Act 4 lush green sunlit botanical grove: varied organic trees toward outer edges,
// fuller lower leafy crowns and slimmer graceful curved trunks (NO cloned vertical grey poles!)
inline void buildAct4Forest(FractalForest& forest) {
    forest.bvh.clear();
    forest.trees.clear();
    Vec2 dummy(0.0f, 0.0f);

    struct TreeSpec { float x, z, y, scale, leanX, leanZ, spread, trunkH, radM; int depth; uint32_t seed; };
    const TreeSpec specs[] = {
        // Left outer lush varied botanical trees (different heights, low leafy crowns, slender organic trunks!)
        {-3.45f, -5.6f, -0.35f, 1.42f,  0.22f,  0.06f, 1.28f, 0.72f, 0.72f, 4, 41017u},
        {-2.05f, -8.8f, -0.25f, 1.68f,  0.10f, -0.04f, 1.24f, 0.85f, 0.68f, 4, 42043u},
        {-5.10f, -9.2f, -0.30f, 1.85f,  0.14f,  0.03f, 1.32f, 0.78f, 0.74f, 3, 43067u},
        // Right outer lush varied botanical trees (asymmetric heights & branch sweeps!)
        { 3.30f, -6.4f, -0.35f, 1.54f, -0.20f,  0.05f, 1.26f, 0.76f, 0.70f, 4, 44089u},
        { 2.15f, -9.6f, -0.25f, 1.38f, -0.12f, -0.05f, 1.22f, 0.68f, 0.66f, 4, 45119u},
        { 5.05f, -8.5f, -0.30f, 1.80f, -0.15f,  0.04f, 1.30f, 0.80f, 0.72f, 3, 46141u},
    };

    for (const auto& sp : specs) {
        forest.addTree(
            Vec3(sp.x, sp.y, sp.z),
            sp.scale,
            sp.leanX,
            sp.leanZ,
            sp.depth,
            sp.seed,
            dummy,
            true,
            0.105f * sp.scale, // fuller soft lush sunlit green leaves!
            sp.spread,
            sp.trunkH,
            sp.radM
        );
    }
    forest.finalize();
}
