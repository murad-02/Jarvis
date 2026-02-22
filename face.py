import cv2

def authenticate():
    cap = cv2.VideoCapture(0)

    print("Face Authentication: Press Q to allow access")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Jarvis Face Authentication", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return True