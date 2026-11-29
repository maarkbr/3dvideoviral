"""Prepara um trecho de vídeo para a biblioteca de componentes (v2):
- base.mp4   : tratamento de cor único (pretos profundos, contraste, saturação −15%, quente nas altas luzes,
               roll-off das altas luzes, FUNDO −1 EV pela máscara da pessoa, vinheta −20%). Rosto intacto.
- pessoa.webm: só a pessoa, com alfa (VP9 yuva420p), para colocar texto ATRÁS dela.
- rosto.json : caixa de proteção do rosto por quadro (detecção BlazeFace + 8% de margem), em px de 1080×1920.
Uso: python prepara_base.py <entrada.mp4> <pasta_saida>"""
import json, os, subprocess, sys
import numpy as np, torch, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

RVM = r"C:\Cortes\_ferramentas\RobustVideoMatting"
MODELO_ROSTO = r"C:\Cortes\_ferramentas\modelos\blaze_face_short_range.tflite"
W, H, FPS = 1080, 1920, 30
EV_FUNDO = 0.5          # −1 EV
MARGEM = 0.08


def grade(fr, al):
    x = fr.astype(np.float32) / 255
    # roll-off suave das altas luzes (acima de 0,62 comprime)
    k = 0.62
    x = np.where(x > k, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k) * 1.6)) / (1 - np.exp(-1.6)), x)
    # contraste nos meios-tons com pretos profundos
    x = np.clip((x - 0.04) / 0.96, 0, 1); x = x ** 1.08
    # saturação −15%
    l = (0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2])[..., None]
    x = l + (x - l) * 0.85
    # tom quente leve nas altas luzes
    hi = np.clip((l - 0.55) / 0.45, 0, 1)
    x[..., 0] += 0.025 * hi[..., 0]; x[..., 2] -= 0.03 * hi[..., 0]
    # fundo −1 EV (pessoa intacta)
    x = x * (al + (1 - al) * EV_FUNDO)
    return np.clip(x, 0, 1)


def main():
    ent, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    sys.path.insert(0, RVM)
    from model import MattingNetwork
    m = MattingNetwork("resnet50").eval().cuda()
    m.load_state_dict(torch.load(rf"{RVM}\modelos\rvm_resnet50.pth", map_location="cuda"))
    det = vision.FaceDetector.create_from_options(
        vision.FaceDetectorOptions(base_options=BaseOptions(model_asset_path=MODELO_ROSTO), min_detection_confidence=0.4))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.20 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.45) / (H * 0.62)) ** 2, 0, 1) ** 1.5
    vin = vin[..., None]
    leitor = subprocess.Popen(["ffmpeg", "-v", "error", "-i", ent, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    base_w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-i", ent, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", os.path.join(out, "base.mp4")], stdin=subprocess.PIPE)
    fg_w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "6M", "-deadline", "realtime",
                             "-cpu-used", "8", "-row-mt", "1", "-auto-alt-ref", "0", os.path.join(out, "pessoa.webm")], stdin=subprocess.PIPE)
    rec = [None] * 4; caixas = []; i = 0; ult = None
    with torch.no_grad():
        while True:
            buf = leitor.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                break
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            t = torch.from_numpy(fr.astype(np.float32) / 255).permute(2, 0, 1)[None].cuda()
            _, pha, *rec = m(t, *rec, downsample_ratio=0.25)
            al = pha[0, 0].cpu().numpy()[..., None]
            x = grade(fr, al) * vin
            img = (x * 255 + 0.5).astype(np.uint8)
            base_w.stdin.write(img.tobytes())
            rgba = np.dstack([img, (al[..., 0] * 255).astype(np.uint8)])
            fg_w.stdin.write(rgba.tobytes())
            r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr)))
            if r.detections:
                b = max(r.detections, key=lambda d: d.bounding_box.width * d.bounding_box.height).bounding_box
                mx, my = b.width * MARGEM, b.height * MARGEM
                ult = [round(b.origin_x - mx), round(b.origin_y - my), round(b.origin_x + b.width + mx), round(b.origin_y + b.height + my)]
            # luminância média do rosto na imagem tratada (para o portão de consistência)
            lum = None
            if ult:
                x0, y0, x1, y1 = [max(0, v) for v in ult]
                lum = round(float((0.2126 * img[y0:y1, x0:x1, 0] + 0.7152 * img[y0:y1, x0:x1, 1] + 0.0722 * img[y0:y1, x0:x1, 2]).mean()), 2)
            caixas.append({"q": i, "t": round(i / FPS, 3), "caixa": ult, "lum": lum})
            i += 1
    for p in (base_w, fg_w):
        p.stdin.close(); p.wait()
    leitor.wait()
    json.dump(caixas, open(os.path.join(out, "rosto.json"), "w"), indent=0)
    bx = np.array([c["caixa"] for c in caixas if c["caixa"]])
    print(f"ok {i} quadros | caixa do rosto x {bx[:,0].min()}–{bx[:,2].max()}  y {bx[:,1].min()}–{bx[:,3].max()} "
          f"(mediana {np.median(bx, 0).astype(int).tolist()})")


if __name__ == "__main__":
    main()
