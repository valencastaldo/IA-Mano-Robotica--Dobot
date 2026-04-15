import time

x_suave = 0
y_suave = 0
alpha = 0.2

ultima_accion = "SOLTAR"

while True:
    try:
        with open(r"C:\Users\Victor\Desktop\IA BRAZO ROBOTICO\coords.txt", "r") as f:
            data = f.read()

        if data:
            x, y, accion = data.split(",")

            x = int(x)
            y = int(y)

            # -------- SUAVIZADO --------
            x_suave = int(alpha * x + (1 - alpha) * x_suave)
            y_suave = int(alpha * y + (1 - alpha) * y_suave)

            x = x_suave
            y = y_suave

            print("Coords:", x, y, accion)

            # -------- MAPEO --------
            x_robot = 200 + (x - 320) * 0.3
            y_robot = (y - 240) * 0.3

            x_robot = max(150, min(250, x_robot))
            y_robot = max(-100, min(100, y_robot))

            print("Robot:", x_robot, y_robot)

            # -------- BOTÓN --------
            if accion == "AGARRAR" and ultima_accion == "SOLTAR":
                print("🔥 ACTIVADO UNA VEZ")

                # ACA VA EL ROBOT

            ultima_accion = accion

    except:
        print("Error leyendo archivo")

    time.sleep(0.1)