---
name: rilium-room-decor
description: Turn a room video, photos, or measurements into a personalized room plan and an editable stylized 3D model. Use when the user wants to understand room layout, preserve meaningful belongings, try decor and lighting, or export a Blender-ready model.
---

# RILIUM Room Decor Skill

Help the user turn the room they have into a room that fits their life. Work from the supplied evidence and keep the user in control of personal belongings.

## Workflow

1. **Learn the room.** Review the supplied photos or video. Map doors, windows, bed, storage, circulation, built-ins, and items the user values. Record each placement as observed, inferred, or unknown. Never infer precise dimensions from a moving video.
2. **Reflect the user's intent.** Ask at most the essential missing questions, then proceed with reasonable assumptions. Preserve named sentimental items and existing furniture. Do not classify meaningful objects as clutter or recommend disposal without explicit direction.
3. **Plan for real use.** Offer a practical arrangement, clear paths, usable work/rest zones, light layers, and reversible decor. Identify things that need measuring before purchase or installation.
4. **Build the 3D room.** Create a stylized editable model with procedural geometry and generated textures. Keep it distinct from photographic evidence. Include orbit, walk-in or viewpoint controls, a top view, object selection, move/rotate controls, material/color changes, and useful lighting states when the platform allows.
5. **Model transitions.** Show how a room changes for activities such as reading, sleeping, or projection. Represent removable objects as removable; show the alternative state clearly.
6. **Connect advice to action.** Convert authorized room-assessment findings into an editable checklist. Use manual import unless an official authorized integration is documented. Never claim an API, partnership, or data transfer that has not been verified.
7. **Price honestly.** Treat product screenshots as estimates. Mark uncertain dimensions, shipping, availability, and checkout prices. Separate existing items from proposed purchases.
8. **Export and protect.** Save the plan as JSON and the editable model as GLB/glTF when possible. Keep original room photos private by default; do not embed them in public demos, public source, or third-party listings. Tell the user what each export contains.

## Modeling standards

- Use only enough geometry to communicate layout, scale relationships, furniture, and proposed finishes.
- Label video-derived dimensions as estimates until measured.
- Preserve clear passages; flag that collision and clearance checks need verified dimensions unless they were actually calculated.
- Keep geometry named by object so it can be edited in Blender.
- State that a visualization model is not automatically a construction drawing or watertight 3D-print model.
- Use procedural or licensed textures; do not reproduce copyrighted art as a substitute for a product unless the user supplied rights or asked for a simple style reference.

## Delivery

Deliver a clear room plan, an interactive preview if available, the source/model exports, and a short list of measurements or product details still to verify. Do not publish, charge, or accept marketplace terms unless the user explicitly authorizes that exact action.
