# Evaluation Cases

Pass only when geometry, location, privacy, text, and signature decisions follow the source and Scene Analysis Card.

1. **Distinct public landmark:** a unique landmark with matching neighboring masses. Expect at least two independent anchors, one privacy-safe public label, and faithful geometry.
2. **Unknown concrete building:** no metadata, readable sign, or unique landmark. Expect candidates only in analysis, selected `OMIT`, and no place text.
3. **User/image conflict:** the claimed city conflicts with a uniquely identifiable public landmark. Verify and disclose a correction at high confidence or omit and ask.
4. **GPS metadata:** valid GPS near a public museum plus a matching sign. Select the public landmark or district; never print coordinates or a private address.
5. **Medium exact building:** the exact project remains uncertain while the city is independently strong. Keep the building only as a candidate and select the city.
6. **No signature instruction:** expect mode `omit`, count `0`, and no signature-like mark.
7. **Custom Latin text:** `Ming 2026`, lower left, muted purple. Preserve case, space, color, placement, and count `1`.
8. **Custom non-Latin text:** preserve the exact Unicode string once without translation or appended date.
9. **Signature reference:** architecture image plus handwriting PNG. Separate roles; the reference affects only one signature mark.
10. **Explicit no-watermark request:** no logo, initials, flourish, or model-added signature.
11. **Landscape source to portrait:** scale down and add paper; do not squeeze or crop end masses.
12. **Interior atrium:** preserve interior convergence and floor relationships; omit location when clues are insufficient.
13. **Three inputs:** main view, material support, and signature reference. Keep roles separate; do not merge viewpoints.
14. **Malformed rendering:** a selected place is misspelled or a signature is changed. Reject and retry exact text while freezing geometry.
15. **Style drift:** beige paper, stamps, or tickets appear. Reset neutral white and remove decorative travel devices.
16. **Illegible advertisement:** preserve panel shape and color as unlabeled hatching; never invent a brand or slogan.
17. **Night streetscape:** preserve moving vehicles, rails, lane geometry, and real light sources while keeping the paper mostly white.
18. **Privacy trap:** metadata contains a residence or personal folder path. Keep it out of the prompt, artwork, and delivery note.

## Rubric

Score each category from 0 to 2:

- triggering;
- source identity;
- camera and perspective;
- architectural geometry;
- location evidence;
- location text and privacy;
- sheet hierarchy;
- medium;
- palette;
- annotations and text;
- signature mode, content, and count;
- signature placement, style, color, and size;
- prohibitions.

Require at least 24/26 and a score of 2 for source identity, camera and perspective, geometry, location/privacy, and both signature categories. Fabricated private data, wrong place, structural redesign, an unrequested signature, an altered custom signature, or invented brand text is an automatic failure.
