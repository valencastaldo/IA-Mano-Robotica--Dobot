import cv2
import mediapipe as mp

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(max_num_faces=1, refine_landmarks=False)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ No se pudo abrir la cámara")
    exit()

MOUTH_POINTS = [13, 14, 78, 308]
EYEBROW_POINTS = [65, 66, 70, 63, 295, 296, 300, 293]

base_ceja = None  # calibración

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error cámara")
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    if result.multi_face_landmarks:

        for face_landmarks in result.multi_face_landmarks:

            # -------- BOCA --------
            x_total = 0
            y_total = 0

            for i in MOUTH_POINTS:
                lm = face_landmarks.landmark[i]
                x = int(lm.x * w)
                y = int(lm.y * h)

                x_total += x
                y_total += y

                cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)

            cx = x_total // len(MOUTH_POINTS)
            cy = y_total // len(MOUTH_POINTS)

            cv2.circle(frame, (cx, cy), 6, (0, 0, 255), -1)

            # -------- CEJAS --------
            y_eyebrow = 0

            for i in EYEBROW_POINTS:
                lm = face_landmarks.landmark[i]
                x = int(lm.x * w)
                y = int(lm.y * h)

                y_eyebrow += y
                cv2.circle(frame, (x, y), 4, (255, 0, 0), -1)

            y_eyebrow = y_eyebrow // len(EYEBROW_POINTS)

            # -------- CALIBRACIÓN --------
            if base_ceja is None:
                base_ceja = y_eyebrow

            # -------- DETECCIÓN --------
            if y_eyebrow < base_ceja - 15:
                accion = "AGARRAR"
            else:
                accion = "SOLTAR"

            print(cx, cy, accion)

            # guardar
            with open(r"C:\Users\Victor\Desktop\IA BRAZO ROBOTICO\coords.txt", "w") as f:
                f.write(f"{cx},{cy},{accion}")

            cv2.putText(frame, accion, (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    else:
        cv2.putText(frame, "NO DETECTA CARA", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("IA Camara", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()