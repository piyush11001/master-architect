# Blender skills 07 — Lighting: sun, sky, HDRI, interiors, night (B077–B086)

### B077 · Sun at the real site position
**Use:** every exterior.
**Do:** `mp.sun_and_sky(lat, lon, datetime, tz_hours, north_deg)` — computes solar elevation/azimuth (NOAA approximation, tested: Goa 21 Dec noon ≈ 51°), sets a Sun lamp (angle 0.53° for crisp shadows, strength 3–5) and a physical sky (5.2: MULTIPLE_SCATTERING; older: NISHITA). Pick time to light the main façade (e.g. 10:30 for an E-facing entry, 15:30 for W).
**Check:** shadow direction matches the site plan north.

### B078 · Sky / HDRI choice
**Use:** mood and realism.
**Do:** physical sky for accurate sun studies; HDRI (Poly Haven, 16–32K for visible backgrounds, 4–8K for lighting only) for realistic clouds and colour — rotate so the HDRI sun matches the lamp, or disable the lamp and use the HDRI sun; `mp.hdri(path, strength, rotation)`.
**Check:** only one dominant sun direction (HDRI sun and lamp aligned).

### B079 · Exposure and colour management
**Use:** every render.
**Do:** AgX (5.x default) view transform, Look "None"/"Punchy" sparingly, exposure −1.0 … +0.5 (daylight with physical sky often −0.5 to −1); never fix exposure by dimming the sun only. `mp.color_management('AgX', exposure=-0.5)`.
**Check:** histogram not clipped; white walls ≤ 90 % brightness.

### B080 · Shadow / sun study animation
**Use:** site analysis sheets, massing decisions (A034), shading design.
**Do:** keyframe `mp.sun_and_sky` for 21 Mar/21 Jun/21 Sep/21 Dec at 09:00, 12:00, 15:00 (or hourly) → top ortho + axonometric workbench/EEVEE renders → contact sheet.
**Check:** each frame labelled with date/time.

### B081 · Interior daylight
**Use:** interior renders.
**Do:** sun + sky through real openings; portals are not needed in Cycles 4.x+ with light tree but raise bounces (diffuse 4–8); exposure +0.5 … +1.5; slightly warm sun, cool sky fill; Light Paths: clamp indirect 10.
**Check:** no black corners; window views show the exterior (HDRI or modelled context).

### B082 · Artificial lights (IES, area, spots)
**Use:** interiors, dusk/night, retail.
**Do:** real fixtures from the reflected ceiling plan: area lights for panels (power in W, 3000–4000 K via Blackbody), spots with IES profiles (IES Texture node) for downlights, linear LEDs as thin area lights; colour temperatures: 2700–3000 K hospitality/residential, 4000 K office/retail.
**Check:** light levels plausible (offices bright, corridors dimmer); no light leaks through walls (walls have thickness).

### B083 · Dusk / night exterior
**Use:** "blue hour" hero shots.
**Do:** sun just below horizon (elevation −2 … −6°) or a dusk HDRI, warm interior lights on behind glass (area lights per floor), façade uplights, street lights (B075), exposure +1 … +2, keep the sky slightly brighter than the building silhouette.
**Check:** interiors visible and warm; sky still blue, not black.

### B084 · Light linking, shadow catchers, compositing tricks
**Use:** controlling problem areas.
**Do:** light linking (4.0+) to light only selected objects (e.g. fill a dark façade), shadow catcher planes for photo backplates, holdout for compositing, emission strength limits to avoid fireflies.
**Check:** tricks invisible in the final image.

### B085 · Atmosphere and volumetrics
**Use:** depth, god rays through atria, misty mornings.
**Do:** world volume (Principled Volume density 0.0005–0.002) or a volume cube around the scene; for EEVEE use volumetrics settings; fake depth with a mist pass in compositing (cheaper).
**Check:** render time acceptable; noise handled by denoiser.

### B086 · Daylight analysis (indicative)
**Use:** checking daylight/glare (A123) in Blender.
**Do:** false-colour approach: overcast sky (uniform), Cycles render of a plan view at work-plane height with a "Filmic False Color"/"False Color" view transform if available, or bake irradiance onto a plane; compare zones. Say it is indicative, not a certified simulation (use Climate Studio/Ladybug/Radiance for compliance).
**Check:** results shown as a qualitative heat map with a legend.
