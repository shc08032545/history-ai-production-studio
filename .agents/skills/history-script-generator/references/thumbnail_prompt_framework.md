# Historical Cinematic Thumbnail Prompt Framework (9:16)

Master specification for generating vertical `9:16` historical documentary poster thumbnails with readable multi-line Thai typography and authentic scene grounding.

---

## 1. Visual Style Baseline

- **Format & Resolution:** Vertical `9:16` (`1080x1920`), ultra-realistic historical cinematic poster, photorealistic 8K, ARRI Alexa 65 / 70mm IMAX look.
- **Contrast & Atmosphere:** High natural filmic contrast, deep shadows, directional rim/key lighting, volumetric smoke/haze, authentic aged metal, wood, skin, and fabric textures.
- **Background Clarity Rule (No Artificial Blur):** Keep the historical location and battle/drama context clearly recognizable — **never apply heavy artificial bokeh or blurred backgrounds** that hide where the scene takes place.

---

## 2. Composition Rules

1. **Hero Subject (40–50% Frame Share):**
   - Place the primary historical figure prominently in the lower-center foreground.
   - Direct, intense eye contact with the camera or emotionally charged expression anchored to the episode's central conflict.
   - Historically accurate armor, headdress, robes, weapons, and weathered facial details matching `[CHAR-A]`.
2. **Contextual Midground & Background:**
   - Show the iconic historical environment (`[LOC-1]`), siege engines, warships, or army formations clearly beneath a moody or stormy sky.
   - Reserve the **upper third** of the frame with dark storm clouds, smoke plumes, or atmospheric shadows to guarantee high contrast for the Thai headline.
3. **Zero Face Obstruction:**
   - Typography must never overlap the hero's face, eyes, or primary storytelling gesture.

---

## 3. Multi-Line Thai Text Overlay Specification

Always separate each typography group with its own quoted line and a blank line (`เว้นบรรทัด`) so image models render crisp stacked lines:

```text
Thai Text Overlay:
"[Series Name]"

"[EP.X]"

"[Main Headline in Thai]"
```

### Example

```text
Thai Text Overlay:
"มองโกลบุกยุโรป"

"EP.2"

"วันสิ้นโลกแห่งแม่น้ำซาโย ปราการเกวียนมรณะ"
```

### Typography Material & Lighting Integration

- **Upper Line (`"[Series Name] [EP.X]"`):** Embossed metallic platinum-gold lettering centered cleanly above the main title.
- **Lower Main Headline (`"[Main Headline in Thai]"`):** Massive, bold weathered antique-gold / dark-bronze engraved lettering with crisp geometric strokes, subtle distressed edges, faint dust haze around the letters, and directional drop shadow grounded inside the scene's lighting.

---

## 4. Standard Prompt Template

```text
SAVE AS: THUMBNAIL_[Episode_Title].png

Ultra-realistic historical cinematic movie poster, vertical 9:16, photorealistic 8K, ARRI Alexa 65, 70mm IMAX cinematography, high natural filmic contrast, volumetric lighting, realistic historical atmosphere.

SUBJECT: [Hero character matching CHAR-A], occupying 45% of the lower-center foreground, facing forward toward the camera with intense determined expression, historically accurate [armor/garments/weapon], weathered skin, dust and sweat catching directional warm firelight.

ENVIRONMENT: [Specific historical location matching LOC-1] clearly visible and sharp behind the character (no blurry background), [climactic historical action/armies/ships/fortress], dark storm clouds and rising smoke filling the upper third of the frame.

Thai Text Overlay:
"[Series Name]"

"[EP.X]"

"[Main Headline in Thai]"

TYPOGRAPHY INTEGRATION: Positioned neatly in the upper third over dark smoke and clouds without covering the character's face. Upper line "[Series Name] [EP.X]" in embossed metallic platinum-gold; main headline "[Main Headline in Thai]" in massive bold weathered antique-gold lettering with dark bronze texture, sharp edges, subtle atmospheric dust haze, and grounded directional shadow.

NEGATIVE: No blurry background, no bokeh wash, no anime, no cartoon, no CGI plastic skin, no modern elements, no watermark, no misspelled Thai glyphs, no extra random text.
```
