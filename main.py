#!/usr/bin/env python3
"""Lock the Character, Lock the Look: reusable AI video formula."""
import os

FORMULA = """LOCK THE CHARACTER, LOCK THE LOOK
1 SHEET: front/side/3-4+neutral/smile/surprised,1 outfit. Freeze anchors verbatim: face,hair,outfit,palette,proportions. Ex:Mika,9,round face,7 freckles,teal bob #0E7C86,mustard hoodie #E9B44C,head:body 1:3.5. Never reword anchors.
2 SHOT:[anchors]+[1 action]+[WS/MS/CU,35mm,push-in]+[soft key,left]+[flat 2D,thick outline]. Neg:extra fingers,morphing face,outfit/hair change,text,watermark,blur.
3 CONTINUITY: Sheet ref every shot w0.8,seed 421337,LoRA/adapter w0.7 if any; lock wardrobe/props/set; keyframe first+last,animate between; next starts on prior last frame.
4 SOUND: 1 voice ref 10s clean,same pitch/pace; dialogue 2.2 words/s,TTS first,lip-sync to final wav; music -18dB,ambience -24dB,SFX on action.
5 QC: Pause/shot:face/hair/outfit=sheet? Regen/inpaint flicker/artifacts; upscale 2x,interpolate 24fps,export 1920x1080 H.264. Reject mismatch.
6 FIX: Drift=w0.9+CU; swap=anchors first; flicker=shots ≤4s; lip off=shift audio ±2 frames."""


def main():
    assert len(FORMULA) <= 1000, len(FORMULA)
    print(FORMULA)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
