"""Stage 4C - static mesh LOD pipeline for vegetation.

Reusable authoring step: takes every mesh listed in VEG_MESHES that is missing a
cheap enough LOD chain, builds LOD1..LOD4 by duplication + reduction, sets
explicit LOD screen-size thresholds and writes a JSON report of the resulting
triangle counts so the verification doc can quote real numbers.

Run once per project state. It is idempotent: an existing tail LOD chain is
rebuilt from scratch (remove_lods first) so screen sizes and reduction
percentages stay in sync with the constants below.
"""

import json
import os

import unreal

VEG_DIR = "/Game/TheWhisperingWilds/World/Vegetation/Meshes"
VEG_MESHES = [
    "SM_Veg_Conifer_TEMP",
    "SM_Veg_Broadleaf_TEMP",
    "SM_Veg_Snag_TEMP",
    "SM_Veg_Shrub_TEMP",
    "SM_Veg_Fern_TEMP",
    "SM_Veg_Grass_TEMP",
    "SM_Veg_Rock_TEMP",
    "SM_Veg_Log_TEMP",
]

# LOD0 keeps 100%. The tail is deliberately conservative: these are already
# low-poly proxies, and an aggressive chain would collapse them to nothing.
REDUCTION = [1.0, 0.65, 0.42, 0.26, 0.14]
# Screen size at which each LOD takes over (fraction of screen height).
SCREEN_SIZES = [1.0, 0.55, 0.28, 0.14, 0.06]

REPORT = r"D:/TheWhisperingWilds/Saved/Profiling/stage4c_lods.json"

lib = unreal.EditorStaticMeshLibrary
smes = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
CRIT = getattr(unreal, 'StaticMeshReductionTerimationCriterion', None)


def tri_counts(mesh):
    n = mesh.get_num_lods()
    out = []
    for i in range(n):
        try:
            out.append(mesh.get_num_triangles(i))
        except Exception:
            out.append(None)
    return out


def make_settings(pct):
    s = unreal.MeshReductionSettings()
    s.percent_triangles = pct
    s.max_deviation = 0.0
    if CRIT is not None:`n        s.termination_criterion = getattr(CRIT, 'TRIANGLES', s.termination_criterion)
    s.silhouette_importance = 1.0
    s.shading_importance = 1.0
    s.texture_importance = 1.0
    s.recalculate_normals = True
    s.base_with_adjacency = True
    s.vertex_color_import_option = unreal.VertexColorImportOption.REPLACE
    return s


def build(mesh_path):
    mesh = unreal.load_asset(mesh_path)
    entry = {"path": mesh_path, "name": mesh.get_name() if mesh else None}
    if mesh is None:
        entry["error"] = "load failed"
        return entry

    # policy: Nanite must stay off on this D3D11/SM5 target
    try:
        ns = mesh.get_editor_property("nanite_settings")
        if ns.enabled:
            ns.enabled = False
            mesh.set_editor_property("nanite_settings", ns)
            entry["nanite_disabled"] = True
    except Exception as exc:
        entry["nanite_error"] = str(exc)

    entry["tris_before"] = tri_counts(mesh)
    entry["lods_before"] = mesh.get_num_lods()

    try:
        lib.remove_lods(mesh)
    except Exception as exc:
        entry["remove_error"] = str(exc)

    # duplicate LOD0 four times, then reduce each tail
    try:
        lib.set_lods_with_notification(mesh, [mesh] * (len(REDUCTION) - 1), True)
    except Exception as exc:
        entry["set_lods_error"] = str(exc)

    applied = []
    for i in range(1, len(REDUCTION)):
        try:
            lib.set_lod_reduction_settings(mesh, i, make_settings(REDUCTION[i]))
            applied.append(i)
        except Exception as exc:
            entry.setdefault("reduction_errors", []).append("LOD%d %s" % (i, exc))
    entry["reduction_applied"] = applied

    try:
        smes.set_lod_screen_sizes(mesh, SCREEN_SIZES[: max(2, len(REDUCTION))])
    except Exception as exc:
        entry["screen_size_error"] = str(exc)

    try:
        unreal.EditorAssetLibrary.save_loaded_asset(mesh, False)
    except Exception as exc:
        entry["save_error"] = str(exc)

    entry["lods_after"] = mesh.get_num_lods()
    entry["tris_after"] = tri_counts(mesh)
    try:
        entry["screen_sizes"] = [round(x, 4) for x in smes.get_lod_screen_sizes(mesh)]
    except Exception:
        pass
    return entry


entries = []
for name in VEG_MESHES:
    entries.append(build("%s/%s" % (VEG_DIR, name)))

os.makedirs(os.path.dirname(REPORT), exist_ok=True)
with open(REPORT, "w", encoding="utf-8") as h:
    json.dump({"reduction": REDUCTION, "screen_sizes": SCREEN_SIZES, "meshes": entries}, h, indent=1)

result = {"report": REPORT, "meshes": entries}
