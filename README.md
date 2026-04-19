import cv2
import mediapipe as mp
import time

# -------- MEDIA PIPE --------
mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    max_num_faces=1,
    refine_landmarks=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# -------- CÁMARA --------
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ No se pudo abrir la cámara")
    exit()

# -------- PUNTOS --------
UPPER_LIP = 13
LOWER_LIP = 14

base_boca = None
last_write = time.time()

# -------- LOOP --------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    accion = "SIN DETECCION"
    cx, cy = 0, 0

    if result.multi_face_landmarks:
        for face_landmarks in result.multi_face_landmarks:

            # -------- BOCA --------
            lm_up = face_landmarks.landmark[UPPER_LIP]
            lm_down = face_landmarks.landmark[LOWER_LIP]

            x_up, y_up = int(lm_up.x * w), int(lm_up.y * h)
            x_down, y_down = int(lm_down.x * w), int(lm_down.y * h)

            cx = (x_up + x_down) // 2
            cy = (y_up + y_down) // 2

            # Distancia vertical de la boca
            apertura_boca = abs(y_down - y_up)

            # -------- CALIBRACIÓN --------
            if base_boca is None:
                base_boca = apertura_boca

            # -------- ACCIÓN --------
            if apertura_boca > base_boca + 8:
                accion = "AGARRAR"
            else:
                accion = "SOLTAR"

            # Debug visual
            cv2.circle(frame, (x_up, y_up), 3, (0, 255, 0), -1)
            cv2.circle(frame, (x_down, y_down), 3, (0, 0, 255), -1)

    else:
        accion = "NO CARA"

    # -------- TEXTO --------
    cv2.putText(frame, accion, (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    cv2.imshow("IA Camara", frame)

    # -------- GUARDAR --------
    if time.time() - last_write > 0.05:
        with open(r"C:\Users\usuario\Desktop\IA MAGICIAN\Cam IA 64 bits mediapipe\IA-Mano-Robotica--Dobot-PRIMER-UPGRADE\coords.txt", "w") as f:
            f.write(f"{cx},{cy},{accion}")
        last_write = time.time()

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()