# Contexte du projet — Apparence de personnages 3D (Mixamo 30 fps)

## 1. Objectif du projet
Lier un modèle Mixamo (FBX binaire en T-Pose avec skin) à des animations mocap `.bvh` (avec ou sans calibration préalable stockée en configuration), puis produire un `.blend` maître et des exports `.fbx` / `.glb` à 30 fps pour Unity, Unreal Engine et TouchDesigner.

## 2. Environnement matériel et logiciel
- **OS** : Windows 11 (laptop Vector 17 HX AI A2XW)
- **GPU** : NVIDIA RTX 5080 (OptiX / accélération GPU à privilégier quand pertinent)
- **IDE & Python** : VS Code, environnement virtuel `.venv312` (Python 3.12)
- **Moteur 3D** : Blender 4.5 LTS en mode headless (`blender.exe --background --python ...`) pour préserver le skinning FBX et l'animation 30 fps.
- **Add-ons** : gratuits uniquement (ex. Rokoko si compatible 4.5), sinon approche `bpy` native.

## 3. Configuration & interfaces
- **Calibration amont** : `config/calibration.json` (éditable depuis le notebook avant tout appel Blender).
- **Notebook** : `notebooks/01_bvh_mixamo_retargeting.ipynb`.
- **GUI Tkinter** : `ui/app_tkinter.py`, style *flat design* inspiré de Google (Material light : `#f8f9fa`, `#ffffff`, `#dadce0`, `#1a73e8`, console sombre `#202124` / `#e8eaed`, `Segoe UI` / `Consolas`, `1280x720`, un onglet par étape, console non bloquante).

## 4. Workflow de mise à jour par patch (`apply_patch.py`)
- Racine projet : `D:\GITHUB\eminet_bvh2mixamo`.
- Archives attendues : `patch_n_m.zip` avec `manifest.json` (`sha256`, `delete`, `protected`, `selftest`).
- Commande : `python apply_patch.py "$env:USERPROFILE\Downloads\patch_n_m.zip" --dry-run` puis sans `--dry-run`.

## 5. Règles attendues pour les réponses
- Rester ancré sur la piste demandée (sauf comparaison courte).
- Préciser systématiquement le chemin exact de chaque fichier créé ou modifié.
- Zéro fichier à renommer et zéro nom générique (`gemini-code-*.py`).
- Signaler les pièges techniques (densité non uniforme, *popping* à 30 fps, *meshes* annexes comme yeux/cheveux, compatibilité Blender 4.5/5.0, blocage du thread Tkinter, *foot sliding*).
