# ImageGen prompts

Each of the twelve subjects in [entries.json](entries.json) was used in its own built-in ImageGen generation. Replace the subject placeholder with the matching entry’s art field.

> Landscape editorial still life, 3:2, for a premium November 2026 project catalog. Subject: {art}. Own composition, centered with generous margin, clean tactile 3D studio illustration, midnight navy backdrop, soft icy blue key light, restrained warm gold and violet accents, subtle film grain. Do not include legible text, logos, watermark, page framing or captions. Make the main subject immediately recognizable. This is a visual illustration, not a screenshot.

The build script crops each illustration and typesets its title, description, and feature list into the finished JPEG.
