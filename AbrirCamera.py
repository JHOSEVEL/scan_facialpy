import cv2

cap = cv2.VideoCapture(0)


while True:
    ativa, frame = cap.read()

    if not ativa:
        print("Erro ao acessar camera.")
        break
    cv2.imshow('Teste de camera', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()