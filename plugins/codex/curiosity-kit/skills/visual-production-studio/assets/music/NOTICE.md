# Music production source and asset notices

The method, helper scripts, nine template designs, 37 primitive demonstrations, four example programs and bundled media derive from the earlier Curiosity Kit video tooling. Original authored material is covered by the package root MIT license; third-party components retain their separate terms below.

GSAP 3.15.0 retains its original bundled copyright/header. It is separately licensed under the GreenSock standard license: https://gsap.com/standard-license . The method's surrounding software license does not replace that license.

The Fredoka-700 payload is byte-identical to the canonical font at `../captions/fredoka-700.woff2`; both callers share that single payload. Its original OFL notice is `../captions/fredoka-LICENSE.txt`. The recipe stager copies that font and notice into a standalone output and rewrites its reference. There is no duplicate payload in this operation.

The 66 source texture-mask PNGs are excluded from this copy because the supplied subtree lacked file-specific license/provenance mappings. The texture-flip method and its palette/timing examples remain. Supply licensed local PNG masks through the existing `frames` input and staging path; inspect the intended texture treatment before delivery. The surrounding method license does not blanket-clear replacement assets. Original source bytes remain in the private source archive.

System font stacks (Inter, Helvetica, Arial, Playfair Display, JetBrains Mono and others) are not all bundled. Their availability and permitted use must be verified in the actual renderer. Font fallback is not guaranteed pixel-equivalent. Sora typography, where present elsewhere in the production library, is a font identity and is unrelated to the retired video-generation provider.

The living-field curl-noise shader, spectral ray shader and motion recipes retain their source authorship comments. Direct WebGL preparation removes the runtime's remote Three.js dependency while keeping the shader design. Do not infer that a code license clears user-supplied music, photos, logos, trademarks or performer likenesses.
