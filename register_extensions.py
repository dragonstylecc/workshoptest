import json
import time
import os

path = os.path.expandvars(r'%USERPROFILE%\.cursor\extensions\extensions.json')
with open(path, 'r', encoding='utf-8') as f:
    extensions = json.load(f)

ids = [e['identifier']['id'] for e in extensions]
now = int(time.time() * 1000)

if 'mathiasfrohlich.Kotlin' not in ids:
    extensions.append({
        "identifier": {"id": "mathiasfrohlich.Kotlin", "uuid": "d36bad53-910d-481a-a7ee-8992450665f6"},
        "version": "1.7.1",
        "location": {
            "$mid": 1,
            "path": "/c:/Users/lz/.cursor/extensions/mathiasfrohlich.kotlin-1.7.1",
            "scheme": "file"
        },
        "relativeLocation": "mathiasfrohlich.kotlin-1.7.1",
        "metadata": {
            "installedTimestamp": now,
            "pinned": False,
            "source": "gallery",
            "id": "d36bad53-910d-481a-a7ee-8992450665f6",
            "publisherId": "6c0520a7-c10a-45a4-b172-d75ca7dca2c1",
            "publisherDisplayName": "mathiasfrohlich",
            "targetPlatform": "undefined",
            "updated": False,
            "private": False,
            "isPreReleaseVersion": False,
            "hasPreReleaseVersion": False
        }
    })
    print("Added Kotlin extension")

if 'zhuangtongfa.Material-theme' not in ids:
    extensions.append({
        "identifier": {"id": "zhuangtongfa.Material-theme", "uuid": "26a529c9-2654-4b95-a63f-a53da2efdab1"},
        "version": "3.17.5",
        "location": {
            "$mid": 1,
            "path": "/c:/Users/lz/.cursor/extensions/zhuangtongfa.material-theme-3.17.5",
            "scheme": "file"
        },
        "relativeLocation": "zhuangtongfa.material-theme-3.17.5",
        "metadata": {
            "installedTimestamp": now,
            "pinned": False,
            "source": "gallery",
            "id": "26a529c9-2654-4b95-a63f-a53da2efdab1",
            "publisherId": "09068768-992f-4004-a82a-59c48f8231ac",
            "publisherDisplayName": "zhuangtongfa",
            "targetPlatform": "undefined",
            "updated": False,
            "private": False,
            "isPreReleaseVersion": False,
            "hasPreReleaseVersion": False
        }
    })
    print("Added One Dark Pro theme")

# Also clear obsolete file
obsolete_path = os.path.expandvars(r'%USERPROFILE%\.cursor\extensions\.obsolete')
with open(obsolete_path, 'w') as f:
    f.write('{}')
print("Cleared .obsolete")

with open(path, 'w', encoding='utf-8') as f:
    json.dump(extensions, f, ensure_ascii=False)

print(f"Done! Total extensions: {len(extensions)}")
