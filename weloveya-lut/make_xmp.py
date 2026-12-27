"""Profil Lightroom / Camera Raw (.xmp) contenant la meme LUT (table RGB du DNG SDK)."""
import hashlib, struct, zlib
import numpy as np
from make_lut import grade

D = 32  # taille maximale d'une table 3D Adobe
ALPHABET = ("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
            ".-:+=^!/*?`'|()[]{}@%$#")

def base85(data):
    out = []
    for i in range(0, len(data), 4):
        chunk = data[i:i + 4]
        v = int.from_bytes(chunk, "little")
        for _ in range(len(chunk) + 1):  # chiffre faible en premier
            out.append(ALPHABET[v % 85])
            v //= 85
    return "".join(out)

def table():
    a = np.linspace(0, 1, D)
    rgb = np.stack(np.meshgrid(a, a, a, indexing="ij"), -1)  # R, G, B
    q = np.floor(grade(rgb) * 65535 + .5).astype(np.int64)
    nop = (np.arange(D) * 65535 + D // 2) // (D - 1)
    identity = np.stack(np.meshgrid(nop, nop, nop, indexing="ij"), -1)
    delta = ((q - identity) & 0xFFFF).astype("<u2")
    # sRGB (0), courbe sRGB (1), ecretage (0), curseur de 0 a 200 %
    return struct.pack("<4I", 1, 1, 3, D) + delta.tobytes() + struct.pack("<3I2d", 0, 1, 0, 0., 2.)

raw = table()
tid = hashlib.md5(raw).hexdigest().upper()
data = base85(struct.pack("<I", len(raw)) + zlib.compress(raw, 9))
data = data.replace("&", "&amp;")
uuid = hashlib.md5(b"WeLovEya Night v1" + raw).hexdigest().upper()

def alt(tag, text):
    return f'   <crs:{tag}><rdf:Alt><rdf:li xml:lang="x-default">{text}</rdf:li></rdf:Alt></crs:{tag}>\n'

xmp = f'''<x:xmpmeta xmlns:x="adobe:ns:meta/">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about=""
    xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
    crs:PresetType="Look"
    crs:Cluster=""
    crs:UUID="{uuid}"
    crs:SupportsAmount="True"
    crs:SupportsColor="True"
    crs:SupportsMonochrome="False"
    crs:SupportsSceneReferred="True"
    crs:SupportsOutputReferred="True"
    crs:RequiresRGBTables="True"
    crs:CameraModelRestriction=""
    crs:Copyright=""
    crs:ContactInfo=""
    crs:Version="14.0"
    crs:ProcessVersion="11.0"
    crs:ConvertToGrayscale="False"
    crs:RGBTable="{tid}"
    crs:Table_{tid}="{data}"
    crs:HasSettings="True">
''' + alt("Name", "WeLovEya Night v1") + alt("ShortName", "") + alt("SortName", "") \
    + alt("Group", "WeLovEya") + alt("Description", "Scene de nuit, peaux foncees") \
    + '''  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
'''
open("WeLovEya_Night_v1.xmp", "w").write(xmp)
