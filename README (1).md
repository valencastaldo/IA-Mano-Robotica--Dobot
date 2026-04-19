import time
import DobotDllType as dType

# -------- CONECTAR DOBOT --------
api = dType.load()
state = dType.ConnectDobot(api, "", 115200)[0]

if state != dType.DobotConnect.DobotConnect_NoError:
    print("❌ No se pudo conectar al Dobot")
    exit()

print("✅ Dobot conectado")

# -------- CONFIGURACIÓN --------
dType.SetPTPJointParams(api, 150, 150, 150, 150, 150, 150, 150, 150)
dType.SetPTPCoordinateParams(api, 150, 150, 150, 150)
dType.SetPTPCommonParams(api, 50, 50)

# -------- VARIABLES --------
last_x = 0
last_y = 0

smooth = 0.2   # suavizado (0.1 más suave, 0.3 más rápido)
dead_zone = 5  # evita vibraciones

# -------- LOOP --------
while True:
    try:
        # Leer archivo
        with open("coords.txt", "r") as f:
            data = f.read().strip()

        if not data:
            continue

        cx, cy, accion = data.split(",")

        cx = int(cx)
        cy = int(cy)

        # -------- MAPEO CAMARA → ROBOT --------
        x_target = (cx - 320) * 0.4
        y_target = (cy - 240) * 0.4

        # -------- SUAVIZADO --------
        x = last_x + (x_target - last_x) * smooth
        y = last_y + (y_target - last_y) * smooth

        # -------- ZONA MUERTA --------
        if abs(x - last_x) < dead_zone:
            x = last_x
        if abs(y - last_y) < dead_zone:
            y = last_y

        # -------- LIMITES --------
        x = max(min(x, 200), -200)
        y = max(min(y, 200), -200)
        z = 50  # altura fija

        # -------- MOVER DOBOT --------
        dType.SetPTPCmd(api, dType.PTPMode.PTPMOVLXYZMode,
                        x, y, z, 0, 1)

        # -------- PINZA --------
        if accion == "AGARRAR":
            dType.SetEndEffectorGripper(api, 1, 1, 1)
        else:
            dType.SetEndEffectorGripper(api, 1, 0, 1)

        # Guardar última posición
        last_x = x
        last_y = y

        time.sleep(0.05)

    except Exception as e:
        print("Error:", e)
        time.sleep(0.1)