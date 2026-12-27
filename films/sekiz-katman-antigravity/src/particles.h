#pragma once

#include "bvh.h"
#include "math_utils.h"
#include <cmath>

enum ParticleMat : uint8_t {
    PMAT_WATER_DROPLET = 10, // clear refractive water droplet in air
    PMAT_GLOW_MOTE     = 11, // delicate glowing luminous mist/bloom mote (Act 1 rebirth & Act 2 crossings)
    PMAT_BUBBLE        = 12, // underwater refractive air bubble (Act 3)
    PMAT_HERO_SPHERE   = 13  // crystal-clear floating hero water sphere (Act 4)
};

// Shared organic irregular angular profile for Act 1's curved liquid splash crown tips
inline float act1IrregularCrownTip(float ang) {
    float v = 0.52f
            + 0.30f * std::sin(ang * 3.0f + 0.7f)
            + 0.25f * std::cos(ang * 5.0f - 1.4f)
            + 0.22f * std::sin(ang * 8.0f + 2.1f)
            + 0.14f * std::cos(ang * 13.0f - 0.5f);
    return clampf(v, 0.10f, 1.35f);
}

// Shared asymmetric angular profile for Act 3's bright outward-arching splash wings
inline float act3IrregularWingProfile(float ang) {
    // Prominent sweeping left & right splash wings, lower open center front so bottle stays readable!
    float wingBias = 0.55f + 0.70f * std::pow(std::fabs(std::cos(ang)), 1.25f);
    float irreg = 0.74f
                + 0.28f * std::sin(ang * 3.0f - 0.4f)
                + 0.22f * std::cos(ang * 6.0f + 1.1f)
                + 0.16f * std::sin(ang * 9.0f + 2.6f);
    return clampf(wingBias * irreg, 0.14f, 1.55f);
}

// Act 1 particles:
// 1) Power-law varied SMALL clear splash droplets tearing off crown tips (2.75 .. 4.3 s)
// 2) Delicate floating golden-aqua sunlit glowing motes rising amid blooming green trees (3.35 .. 5.9 s)
inline void buildAct1Particles(SceneBVH& bvh, float t) {
    bvh.clear();
    if (t < 2.75f) return;

    float dt = t - 2.75f;
    Vec3 impact(0.0f, 0.06f, 1.15f);

    // 1. Varied-size splash droplets (power-law distribution: fine mist + medium + a few hero beads — NO equal balls!)
    if (dt >= 0.0f && dt < 1.65f) {
        const int count = 240;
        for (int i = 0; i < count; ++i) {
            float u1 = hash11(uint32_t(i) * 197u + 13u);
            float u2 = hash11(uint32_t(i) * 353u + 31u);
            float u3 = hash11(uint32_t(i) * 613u + 53u);
            float u4 = hash11(uint32_t(i) * 829u + 73u);
            float u5 = hash11(uint32_t(i) * 1019u + 97u);

            float delay = 0.025f + u4 * 0.26f;
            float age = dt - delay;
            if (age <= 0.0f) continue;

            float angle = u1 * TWO_PI;
            float tipH = act1IrregularCrownTip(angle);

            float speed = lerpf(1.10f, 3.65f, u2) * (0.62f + 0.52f * tipH);
            float elev = lerpf(0.38f, 1.18f, u3);

            float vx = std::cos(angle) * std::cos(elev) * speed;
            float vz = std::sin(angle) * std::cos(elev) * speed;
            float vy = std::sin(elev) * speed;

            float drag = 0.62f;
            float k = (1.0f - std::exp(-drag * age)) / drag;
            float g = 8.8f;

            float startR = 0.16f + 0.55f * smoothstep(0.0f, 0.24f, delay);
            float startY = impact.y + 0.14f + 0.36f * tipH * smoothstep(0.0f, 0.18f, delay);

            Vec3 p(
                impact.x + std::cos(angle) * startR + vx * k,
                startY + vy * k - (g / drag) * (age - k),
                impact.z + std::sin(angle) * startR + vz * k
            );
            if (p.y < 0.01f) continue;

            float lifeFade = 1.0f - smoothstep(0.75f, 1.38f, age);
            // Power-law natural droplet size spectrum: mostly crisp tiny spray (0.005..0.014), some medium, few larger beads!
            float baseR = lerpf(0.005f, 0.032f, std::pow(u5, 2.7f));
            float rad = baseR * smoothstep(0.0f, 0.03f, age) * lifeFade;
            if (rad < 0.0035f) continue;

            Prim sp;
            sp.type = PRIM_SPHERE;
            sp.matId = PMAT_WATER_DROPLET;
            sp.p0 = p;
            sp.r0 = rad;
            sp.r1 = lifeFade;
            bvh.prims.push_back(sp);
        }
    }

    // 2. Delicate sunlit floating glowing motes rising around the blooming green trees during Rebirth (3.35 .. 5.9 s)
    if (t > 3.30f) {
        const int moteN = 68;
        for (int i = 0; i < moteN; ++i) {
            float u1 = hash11(uint32_t(i) * 401u + 901u);
            float u2 = hash11(uint32_t(i) * 719u + 907u);
            float u3 = hash11(uint32_t(i) * 997u + 911u);
            float u4 = hash11(uint32_t(i) * 1237u + 919u);

            float startT = 3.30f + u1 * 1.45f;
            if (t < startT) continue;
            float age = t - startT;

            // Cluster gently around the sunlit pools and outer blooming tree canopies
            float side = (i % 3 == 0) ? lerpf(-0.9f, 0.9f, u2) : ((i % 2 == 0 ? -1.0f : 1.0f) * lerpf(0.85f, 2.55f, u2));
            float zPos = lerpf(-5.8f, 2.6f, u3);
            Vec3 p(
                side + 0.14f * std::sin(t * 1.15f + u4 * TWO_PI),
                0.22f + age * lerpf(0.28f, 0.68f, u4) + 0.08f * std::cos(t * 1.6f + u1 * TWO_PI),
                zPos + 0.10f * std::cos(t * 0.95f + u2 * TWO_PI)
            );

            float fade = smoothstep(0.0f, 0.35f, age) * (1.0f - smoothstep(1.9f, 2.8f, age));
            if (fade < 0.02f) continue;

            // Tiny delicate sunlit pollen/dew sparkle (r = 0.008..0.020 — crisp glowing sparkles, NOT big round balls!)
            Prim sp;
            sp.type = PRIM_SPHERE;
            sp.matId = PMAT_GLOW_MOTE;
            sp.p0 = p;
            sp.r0 = lerpf(0.007f, 0.019f, std::pow(u4, 1.8f));
            sp.r1 = fade * 2.2f; // triggers soft delicate sunlit HDR bloom!
            sp.extra0 = 1.0f;    // warm sunlit-gold-aqua rebirth tint
            bvh.prims.push_back(sp);
        }
    }

    bvh.build();
}

// Act 2 particles: richer luminescent glow motes with HDR bloom at each disc crossing + subtle drifting pearls
inline void buildAct2Particles(SceneBVH& bvh, float t, const float discY[8], float dropY) {
    bvh.clear();

    for (int d = 0; d < 8; ++d) {
        float tHit = 6.65f + 0.68f * float(d);
        float age = t - tHit;
        if (age < 0.0f || age > 1.75f) continue;

        const int perDisc = 34;
        for (int i = 0; i < perDisc; ++i) {
            uint32_t seed = uint32_t(d * 100 + i);
            float u1 = hash11(seed * 263u + 17u);
            float u2 = hash11(seed * 541u + 37u);
            float u3 = hash11(seed * 809u + 59u);
            float u4 = hash11(seed * 1031u + 83u);

            float ang = float(i) * (TWO_PI / float(perDisc)) + (u1 - 0.5f) * 0.38f;
            float spd = lerpf(0.45f, 1.55f, u2);
            float drag = 2.2f;
            float k = (1.0f - std::exp(-drag * age)) / drag;
            float radial = 0.24f + spd * k;
            float vy = lerpf(-0.22f, 0.42f, u3) * k + 0.11f * age;

            float fade = smoothstep(0.0f, 0.05f, age) * (1.0f - smoothstep(0.55f, 1.60f, age));
            if (fade < 0.02f) continue;

            bool isGlow = (i % 2 == 0);
            Prim sp;
            sp.type = PRIM_SPHERE;
            sp.matId = isGlow ? PMAT_GLOW_MOTE : PMAT_WATER_DROPLET;
            sp.p0 = Vec3(std::cos(ang) * radial, discY[d] + vy, std::sin(ang) * radial);
            sp.r0 = lerpf(0.008f, isGlow ? 0.022f : 0.026f, std::pow(u4, 1.6f)) * (0.45f + 0.55f * fade);
            sp.r1 = fade * (isGlow ? 2.45f : 1.0f);
            sp.extra0 = 0.0f; // pure aqua-cyan bloom glow
            bvh.prims.push_back(sp);
        }
    }

    // Gentle ambient glowing & clear micro-motes suspended around the 8-disc stack
    const int ambientN = 64;
    for (int i = 0; i < ambientN; ++i) {
        float u1 = hash11(uint32_t(i) * 317u + 5001u);
        float u2 = hash11(uint32_t(i) * 607u + 5009u);
        float u3 = hash11(uint32_t(i) * 911u + 5011u);
        float u4 = hash11(uint32_t(i) * 1103u + 5021u);

        float yBase = lerpf(-6.2f, 1.6f, u1);
        float y = yBase + 0.14f * std::sin(t * 0.55f + u4 * TWO_PI) + (t - 6.0f) * 0.06f;
        if (std::fabs(y - dropY) > 3.6f) continue;

        float rOrbit = lerpf(0.85f, 2.05f, std::sqrt(u2));
        float ang = u3 * TWO_PI + (t - 6.0f) * lerpf(-0.10f, 0.10f, u4);

        bool isGlow = (i % 3 == 0);
        Prim sp;
        sp.type = PRIM_SPHERE;
        sp.matId = isGlow ? PMAT_GLOW_MOTE : PMAT_WATER_DROPLET;
        sp.p0 = Vec3(std::cos(ang) * rOrbit, y, std::sin(ang) * rOrbit);
        sp.r0 = lerpf(0.007f, 0.018f, std::pow(u4, 1.6f));
        sp.r1 = isGlow ? 1.85f : 0.85f;
        sp.extra0 = 0.0f;
        bvh.prims.push_back(sp);
    }

    bvh.build();
}

// Act 3 particles:
// 1) Rich multi-scale sparkling aerial splash droplets arcing from impact wings (13.55 .. 15.2 s)
// 2) Tiny clinging bubbles releasing from submerged bottle shoulders & base
// 3) Varied vertical buoyant plumes of underwater refractive air bubbles (NO horizontal line!)
inline void buildAct3Particles(SceneBVH& bvh, float t, float bottleBaseY, float bottleScale) {
    bvh.clear();
    if (t < 13.54f) return;

    float dt = t - 13.55f;

    // 1. Rich varied-size aerial splash droplets & fine sparkling mist spray above waterline!
    if (dt >= 0.0f && dt < 1.85f) {
        const int splashN = 320;
        for (int i = 0; i < splashN; ++i) {
            float u1 = hash11(uint32_t(i) * 211u + 31u);
            float u2 = hash11(uint32_t(i) * 431u + 53u);
            float u3 = hash11(uint32_t(i) * 659u + 79u);
            float u4 = hash11(uint32_t(i) * 887u + 97u);
            float u5 = hash11(uint32_t(i) * 1153u + 131u);

            float delay = 0.02f + u4 * 0.28f;
            float age = dt - delay;
            if (age <= 0.0f) continue;

            // Bias droplets toward left & right splash wing fans for dramatic energetic impact!
            float ang = (i < 180)
                ? ((i % 2 == 0 ? 0.0f : PI) + (u1 - 0.5f) * 1.45f)
                : (u1 * TWO_PI);
            float wing = act3IrregularWingProfile(ang);
            float speed = lerpf(1.65f, 4.85f, u2) * (0.62f + 0.50f * wing);
            float elev = lerpf(0.35f, 1.22f, u3);
            float drag = 0.58f;
            float k = (1.0f - std::exp(-drag * age)) / drag;
            float g = 9.4f;

            float r0 = lerpf(0.62f, 0.98f, u4);
            Vec3 p(
                std::cos(ang) * (r0 + std::cos(elev) * speed * k),
                0.08f + 0.30f * wing * smoothstep(0.0f, 0.16f, delay) + std::sin(elev) * speed * k - (g / drag) * (age - k),
                std::sin(ang) * (r0 + std::cos(elev) * speed * k)
            );
            if (p.y <= 0.02f) continue;

            float fade = 1.0f - smoothstep(0.88f, 1.58f, age);
            // Power-law varied droplet sizes: abundant fine crisp sparkling droplets + medium beads
            float rad = lerpf(0.008f, 0.044f, std::pow(u5, 2.3f)) * smoothstep(0.0f, 0.03f, age) * fade;
            if (rad < 0.004f) continue;

            Prim sp;
            sp.type = PRIM_SPHERE;
            sp.matId = PMAT_WATER_DROPLET;
            sp.p0 = p;
            sp.r0 = rad;
            sp.r1 = fade;
            bvh.prims.push_back(sp);
        }
    }

    // 2. Tiny bubbles clinging to submerged bottle rim & base before releasing
    if (dt >= 0.12f) {
        const int clingN = 40;
        float bodyR = bottleScale * 1.018f;
        for (int i = 0; i < clingN; ++i) {
            float u1 = hash11(uint32_t(i) * 173u + 4111u);
            float u2 = hash11(uint32_t(i) * 389u + 4127u);
            float u3 = hash11(uint32_t(i) * 641u + 4133u);

            float ang = (u1 < 0.5f)
                ? lerpf(-1.70f, -0.55f, u1 * 2.0f)
                : lerpf( 0.55f,  1.70f, (u1 - 0.5f) * 2.0f);
            float releaseT = 0.75f + u2 * 2.85f;
            float yLocal = lerpf(0.05f, 1.05f, u3) * bottleScale;
            float yPos = bottleBaseY + yLocal;
            float radPos = bodyR;

            if (dt > releaseT) {
                float relAge = dt - releaseT;
                yPos += relAge * lerpf(0.55f, 1.15f, u3);
                radPos += relAge * 0.14f;
            }
            if (yPos > -0.04f) continue;

            Prim sp;
            sp.type = PRIM_SPHERE;
            sp.matId = PMAT_BUBBLE;
            sp.p0 = Vec3(std::sin(ang) * radPos, yPos, std::cos(ang) * radPos);
            sp.r0 = lerpf(0.010f, 0.028f, u2) * smoothstep(0.12f, 0.30f, dt);
            sp.r1 = 1.0f;
            bvh.prims.push_back(sp);
        }
    }

    // 3. Natural vertical rising bubble plumes emitted from submerged bottle across deep vertical span
    //    (spread cleanly from y=-4.2 up to y=-0.05 so NO flat horizontal crowd forms near waterline!)
    if (dt >= 0.0f) {
        const int bubbleN = 260;
        for (int i = 0; i < bubbleN; ++i) {
            float u1 = hash11(uint32_t(i) * 331u + 7001u);
            float u2 = hash11(uint32_t(i) * 577u + 7013u);
            float u3 = hash11(uint32_t(i) * 823u + 7027u);
            float u4 = hash11(uint32_t(i) * 1093u + 7043u);
            float u5 = hash11(uint32_t(i) * 1409u + 7057u);

            // Continuous staggered emission from plunge & deep buoyant wake
            float cycleT = 2.6f + u4 * 2.2f;
            float localAge = dt - u5 * 1.45f;
            if (localAge <= 0.0f) continue;
            float age = std::fmod(localAge, cycleT);

            float ang = u1 * TWO_PI;
            float radBase = lerpf(0.68f, 1.95f, std::pow(u2, 0.85f));
            // Deep vertical emission range right beneath & around the plunging bottle (-4.3 .. -1.2)
            float startY = lerpf(-4.25f, std::min(-0.85f, bottleBaseY - 0.15f), u3);
            float riseSpeed = lerpf(0.45f, 1.35f, u4);
            float wobbleX = 0.14f * std::sin(age * lerpf(1.7f, 3.6f, u4) + u1 * TWO_PI);
            float wobbleZ = 0.14f * std::cos(age * lerpf(1.5f, 3.3f, u2) + u3 * TWO_PI);

            Vec3 p(
                std::cos(ang) * radBase * (1.0f + 0.14f * age) + wobbleX,
                startY + riseSpeed * age,
                std::sin(ang) * radBase * (1.0f + 0.14f * age) + wobbleZ
            );

            // Keep front label text unobstructed
            if (p.z > 0.25f && std::fabs(p.x) < 0.86f && p.y > bottleBaseY - 0.1f && p.y < 0.0f) {
                p.x += (p.x >= 0.0f ? 0.65f : -0.65f);
            }
            if (p.y > -0.05f) continue;

            float rad = lerpf(0.012f, 0.088f, std::pow(u5, 2.3f))
                      * smoothstep(0.0f, 0.12f, age)
                      * smoothstep(-0.04f, -0.25f, p.y);
            if (rad < 0.006f) continue;

            Prim sp;
            sp.type = PRIM_SPHERE;
            sp.matId = PMAT_BUBBLE;
            sp.p0 = p;
            sp.r0 = rad;
            sp.r1 = 1.0f;
            bvh.prims.push_back(sp);
        }
    }

    bvh.build();
}

// Act 4 particles: 5 asymmetric floating crystal-clear water spheres strictly outside bottle & logo
inline void buildAct4Particles(SceneBVH& bvh, float t) {
    bvh.clear();
    float dt = t - 18.3f;

    struct SphereSpec { float x, y, z, r, bobAmp, bobFreq, phase; };
    const SphereSpec fiveSpheres[5] = {
        {-1.62f, 2.58f,  0.22f, 0.28f, 0.11f, 0.72f, 0.4f},
        {-1.40f, 0.90f,  0.52f, 0.13f, 0.07f, 0.96f, 2.1f},
        { 1.58f, 2.15f, -0.15f, 0.24f, 0.10f, 0.66f, 1.5f},
        { 1.38f, 0.72f,  0.46f, 0.16f, 0.08f, 0.88f, 3.8f},
        { 1.86f, 3.12f, -1.20f, 0.19f, 0.09f, 0.60f, 5.0f},
    };

    float introEase = smoothstep(0.0f, 0.65f, dt);
    for (int i = 0; i < 5; ++i) {
        const auto& h = fiveSpheres[i];
        float ry = h.y + h.bobAmp * std::sin(dt * h.bobFreq + h.phase) + dt * 0.022f;

        Prim sp;
        sp.type = PRIM_SPHERE;
        sp.matId = PMAT_HERO_SPHERE;
        sp.p0 = Vec3(h.x, ry, h.z);
        sp.r0 = h.r * (0.88f + 0.12f * introEase);
        sp.r1 = 1.0f;
        bvh.prims.push_back(sp);
    }

    bvh.build();
}
