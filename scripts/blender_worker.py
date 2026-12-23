import argparse
import json
import sys
from pathlib import Path
import bpy


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--mixamo", required=True)
    p.add_argument("--bvh", required=True)
    p.add_argument("--config", required=True)
    p.add_argument("--out-blend", required=True)
    p.add_argument("--out-fbx", required=True)
    p.add_argument("--out-glb", required=True)
    return p.parse_args(argv)


def load_file_calibration(config_path: Path, bvh_name: str) -> dict:
    data = json.loads(config_path.read_text(encoding="utf-8"))
    base = dict(data.get("default", {}))
    override = data.get("files", {}).get(bvh_name, {})
    base.update(override)
    return base


def main():
    args = parse_args()
    v = bpy.app.version
    if (v[0], v[1]) != (4, 5):
        raise RuntimeError(f"Blender 4.5 requis, détecté : {v[0]}.{v[1]}.{v[2]}")

    cfg = load_file_calibration(Path(args.config), Path(args.bvh).name)
    fps = float(cfg.get("fps", 30.0))
    has_tpose = bool(cfg.get("has_tpose", False))
    ref_frame = int(cfg.get("ref_frame", 0))

    print(f"[INFO] 4.5 OK | bvh={Path(args.bvh).name} | has_tpose={has_tpose} | ref_frame={ref_frame} | fps={fps}")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.render.fps = int(round(fps))
    bpy.ops.import_scene.fbx(filepath=args.mixamo)
    bpy.ops.import_anim.bvh(filepath=args.bvh)

    bpy.ops.wm.save_as_mainfile(filepath=args.out_blend)
    bpy.ops.export_scene.fbx(filepath=args.out_fbx, use_selection=False, add_leaf_bones=False)
    bpy.ops.export_scene.gltf(filepath=args.out_glb, export_format="GLB")


if __name__ == "__main__":
    main()
