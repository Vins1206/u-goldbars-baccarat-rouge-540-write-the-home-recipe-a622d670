import os

TEXT = """Crimson Air — original inspired-by blend, not the commercial formula. 10 ml, 20% parfum.
Perfumery supplier: chemicals/oils below, DPG, 190-proof perfumer's alcohol.
Concentrate 2.00 ml: ambroxan 10% in DPG (ambergris effect) 0.55 ml; amberwood accord 0.50; Hedione (jasmine radiance) 0.30; ethyl maltol 10% in DPG (sugar-cane caramel) 0.18; jasmine sambac absolute 10% 0.15; safraleine (saffron) 10% 0.12; fir balsam absolute 10% 0.08; Atlas cedar oil 0.07; oakmoss absolute 10% 0.05.
Mix ventilated, no flame nearby: base first (ambroxan, amberwood, oakmoss, cedar, fir), then ethyl maltol, Hedione, jasmine, safraleine last. Cap, rest 48 hours. Add 8.00 ml alcohol; macerate 3-4 weeks cool/dark, shake weekly; filter only if cloudy.
Wear 2 sprays max: warm, sweet, woody. Patch-test inner elbow 24 hours (oakmoss/saffron may irritate); not on broken skin. Flammable: no smoking/candles. Label/date; store upright away from heat/light. Settled when sharp alcohol softens to amber-caramel trail.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
